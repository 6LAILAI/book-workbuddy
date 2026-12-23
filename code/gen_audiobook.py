# -*- coding: utf-8 -*-
"""
把章节 Markdown 转成有声书（TTS），用火山方舟 Agent Plan 的 Seed TTS 2.0，
支持传入你训练好的克隆音色 ID。

⚠️ Agent Plan 语音接口要点（与普通方舟不同）：
  - 端点含 /plan：https://openspeech.bytedance.com/api/v3/plan/tts/unidirectional
  - 模型由请求头指定：X-Api-Resource-Id: seed-tts-2.0
  - 鉴权头：X-Api-Key（Agent Plan 专属 API Key）
  - 响应是「多行 JSON」，每行 data 字段是一段 base64 音频，需要按序解码拼接

用法：
    # 1) 先看朗读稿，不消耗额度（强烈建议先跑这个）
    python3 code/gen_audiobook.py --dry-run

    # 2) 用你的克隆音色合成
    python3 code/gen_audiobook.py --speaker S_你的克隆音色ID

    # 其他
    python3 code/gen_audiobook.py --list-speakers      # 查看常用预置音色
    python3 code/gen_audiobook.py --max-chars 300      # 调整单次请求文本长度

输出：
    assets/audio/chapter-01.mp3        合成音频
    assets/audio/chapter-01.script.txt 实际送去朗读的文本（可校对）
"""
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE / "assets" / "audio"

API = "https://openspeech.bytedance.com/api/v3/plan/tts/unidirectional"
RESOURCE_ID = "seed-tts-2.0"
DEFAULT_SPEAKER = "zh_female_vv_uranus_bigtts"
CHARS_PER_SEC = 5.3          # 中文 TTS 实测语速（223 字 ≈ 42 秒），用于估算时长

PRESETS = [
    ("zh_female_vv_uranus_bigtts", "Vv · 活泼女声（官方默认）"),
    ("zh_female_xiaohe_jupiter_bigtts", "小何 · 甜美女声"),
    ("zh_male_yunzhou_jupiter_bigtts", "云舟 · 沉稳男声"),
    ("zh_male_xiaotian_jupiter_bigtts", "小天 · 磁性男声"),
]


# ---------- Markdown → 朗读文本 ----------
def md_to_speech(md: str) -> tuple[str, dict]:
    """把书稿 Markdown 转成适合朗读的纯文本，并返回统计。"""
    out: list[str] = []
    stats = {"tables_skipped": 0, "figures_skipped": 0, "chars": 0}
    lines = md.split("\n")
    i, n = 0, len(lines)

    def clean_inline(s: str) -> str:
        s = s.replace("**", "").replace("`", "")
        # 成对斜体标记去掉，但保留内容
        if s.count("*") % 2 == 0:
            s = s.replace("*", "")
        return s.strip()

    while i < n:
        s = lines[i].strip()

        if not s:
            i += 1
            continue

        # 图片：跳过，图注改为口头提示
        if s.startswith("!["):
            stats["figures_skipped"] += 1
            i += 1
            # 紧随其后的图注
            j = i
            while j < n and not lines[j].strip():
                j += 1
            cap_line = lines[j].strip() if j < n else ""
            if cap_line.startswith("*") and "图" in cap_line[:8]:
                cap = clean_inline(lines[j].strip()).strip("*").strip()
                cap = cap.replace("（本书插图由 AI 生成）", "")
                out.append(f"（插图：{cap}。详见图文版。）")
                i = j + 1
            continue

        # 表格：整块跳过（有声书不念表格）。只在第一次出现时给一句提示，
        # 避免每张表都打断，并把上一句里的「下表」改成「表格」以免指代悬空。
        if s.startswith("|"):
            while i < n and lines[i].strip().startswith("|"):
                i += 1
            stats["tables_skipped"] += 1
            if stats["tables_skipped"] == 1:
                if out:
                    out[-1] = out[-1].replace("下表", "表格")
                out.append("（本章含多张表格，具体数据请对照图文版阅读。）")
            continue

        # 分隔线
        if s == "---":
            i += 1
            continue

        # 标题
        if s.startswith("# "):
            title = clean_inline(s[2:])
            out.append(title + "。")
            i += 1
            continue
        if s.startswith("## "):
            t = clean_inline(s[3:])
            # 去掉 "1.1" 这类编号，念起来更自然
            t = t.split(" ", 1)[1] if t[:1].isdigit() and " " in t else t
            t = t.replace("：", "。")
            out.append(f"下一节，{t}。")
            i += 1
            continue
        if s.startswith("### "):
            out.append(clean_inline(s[4:]) + "。")
            i += 1
            continue

        # 引用块
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(clean_inline(lines[i].strip().lstrip(">").strip()))
                i += 1
            text = "".join(x for x in buf if x)
            if text:
                out.append(text)
            continue

        # 列表项：去掉符号，行末补齐停顿
        if s.startswith("- ") or (s[:1].isdigit() and ". " in s[:4]):
            item = s[2:] if s.startswith("- ") else s.split(". ", 1)[1]
            item = clean_inline(item)
            if item:
                out.append(item if item[-1] in "。！？；：，、" else item + "。")
            i += 1
            continue

        out.append(clean_inline(s))
        i += 1

    text = "\n".join(x for x in out if x)
    stats["chars"] = len(text.replace("\n", "").replace(" ", ""))
    return text, stats


def split_chunks(text: str, max_chars: int) -> list[str]:
    """按句子边界切分，保证每段不超过 max_chars。"""
    chunks: list[str] = []
    buf = ""
    for line in text.split("\n"):
        for sent in _sentences(line):
            if len(buf) + len(sent) <= max_chars:
                buf += sent
            else:
                if buf:
                    chunks.append(buf)
                buf = sent
    if buf:
        chunks.append(buf)
    return [c.strip() for c in chunks if c.strip()]


def _sentences(line: str) -> list[str]:
    buf, res = "", []
    for ch in line:
        buf += ch
        if ch in "。！？；":
            res.append(buf)
            buf = ""
    if buf:
        res.append(buf)
    return res


# ---------- TTS ----------
def read_key() -> str:
    key = os.environ.get("ARK_API_KEY", "").strip()
    f = BASE / ".ark_key"
    if not key and f.is_file():
        key = f.read_text(encoding="utf-8").strip()
    if not key:
        sys.exit("未找到凭证：请设置 ARK_API_KEY，或写入 " + str(BASE / ".ark_key"))
    return key


def tts(key: str, speaker: str, text: str) -> bytes:
    body = {"req_params": {
        "text": text,
        "speaker": speaker,
        "audio_params": {"format": "mp3", "sample_rate": 24000,
                         "enable_timestamp": False},
    }}
    req = urllib.request.Request(
        API,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "X-Api-Key": key,
                 "X-Api-Resource-Id": RESOURCE_ID,
                 "X-Api-Request-Id": str(uuid.uuid4())},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        raw = resp.read()

    audio = bytearray()
    for line in raw.decode("utf-8", "replace").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        if obj.get("code") not in (0, 20000000, None):
            raise RuntimeError(f'TTS 报错 code={obj.get("code")} '
                               f'message={obj.get("message")}')
        if obj.get("data"):
            audio.extend(base64.b64decode(obj["data"]))
    if not audio:
        raise RuntimeError("未收到音频数据")
    return bytes(audio)


def merge_mp3(parts: list[Path], out: Path) -> None:
    if len(parts) == 1:
        shutil.copyfile(parts[0], out)
        return
    if not shutil.which("ffmpeg"):
        out.write_bytes(b"".join(p.read_bytes() for p in parts))
        print("   （本机无 ffmpeg，已直接拼接 mp3 字节）")
        return
    lst = out.with_suffix(".concat.txt")
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat",
                    "-safe", "0", "-i", str(lst), "-c", "copy", str(out)],
                   check=True)
    lst.unlink(missing_ok=True)


def main() -> None:
    args = sys.argv[1:]
    if "--list-speakers" in args:
        for sid, desc in PRESETS:
            print(f"  {sid}  {desc}")
        return

    src_arg = None
    for i, a in enumerate(args):
        if a == "--chapter":
            src_arg = args[i + 1]
    src = Path(src_arg).resolve() if src_arg else \
        sorted((BASE / "chapters").glob("*.md"))[0]
    num = src.name.split("-")[0]

    speaker = os.environ.get("ARK_TTS_SPEAKER", "").strip() or DEFAULT_SPEAKER
    if "--speaker" in args:
        speaker = args[args.index("--speaker") + 1]
    max_chars = int(args[args.index("--max-chars") + 1]) if "--max-chars" in args else 280

    if not AUDIO_DIR.is_dir():
        AUDIO_DIR.mkdir(parents=True)

    text, stats = md_to_speech(src.read_text(encoding="utf-8"))
    chunks = split_chunks(text, max_chars)
    est = stats["chars"] / CHARS_PER_SEC

    script_path = AUDIO_DIR / f"chapter-{num}.script.txt"
    script_path.write_text(text, encoding="utf-8")

    print(f"章节：{src.name}")
    print(f"朗读字数：{stats['chars']} 字｜分 {len(chunks)} 段（每段 ≤{max_chars} 字）"
          f"｜预计时长 ≈ {est/60:.1f} 分钟")
    print(f"跳过表格 {stats['tables_skipped']} 处、图片 {stats['figures_skipped']} 处")
    print(f"朗读稿：{script_path.relative_to(BASE)}")

    if "--dry-run" in args:
        print("\n--- 朗读稿预览（前 900 字）---")
        print(text[:900])
        print("\n（--dry-run：未调用接口，未消耗额度）")
        return

    key = read_key()
    print(f"\n音色：{speaker}")
    print("开始合成…")
    tmp = Path(tempfile.mkdtemp(prefix="tts_"))
    parts: list[Path] = []
    try:
        for idx, c in enumerate(chunks, 1):
            try:
                audio = tts(key, speaker, c)
            except urllib.error.HTTPError as ex:
                print(f"  第 {idx} 段失败 HTTP {ex.code}: "
                      f"{ex.read().decode('utf-8', 'replace')[:300]}")
                return
            p = tmp / f"{idx:03d}.mp3"
            p.write_bytes(audio)
            parts.append(p)
            print(f"  [{idx}/{len(chunks)}] {len(audio)/1024:.0f} KB  {c[:24]}…")
        out = AUDIO_DIR / f"chapter-{num}.mp3"
        merge_mp3(parts, out)
        print(f"\n完成：{out.relative_to(BASE)}  "
              f"({out.stat().st_size/1024/1024:.1f} MB)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
