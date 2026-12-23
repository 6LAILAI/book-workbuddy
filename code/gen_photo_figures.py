# -*- coding: utf-8 -*-
"""
用火山方舟 Agent Plan 的 Seedream 5.0 生成第 1 章写实插图。

⚠️ Agent Plan 与普通方舟调用的三点差异（踩过的坑）：
  1. Base URL 必须带 /plan：https://ark.cn-beijing.volces.com/api/plan/v3
     （用 /api/v3 会直接 401，即使 key 本身有效）
  2. 必须用 Agent Plan 专属 API Key（Coding Plan 等其他方舟 key 不可用）
  3. 模型名用点号写法：doubao-seedream-5.0-pro / 5.0-flash / 5.0-lite
     （连字符长 ID 如 doubao-seedream-5-0-pro-260628 在 plan 端点下不适用）

凭证（按优先级）：
  1. 环境变量 ARK_API_KEY
  2. 项目根目录 .ark_key 文件（单行，已在 .gitignore 忽略）

用法：
    python3 code/gen_photo_figures.py --list
    python3 code/gen_photo_figures.py --only photo-1-01
    python3 code/gen_photo_figures.py                  # 全部
    python3 code/gen_photo_figures.py --model pro|flash|lite

输出：assets/photo-*.jpg

设计原则：
- 只做「写实场景插图」，承担叙事与情绪；数据类信息图（条形图、矩阵、漏斗、
  闭环）仍由 gen_chapter_figures.py 生成 SVG —— AI 生图无法保证数字准确、
  结构可控、文字不错乱，而书稿图表必须精确可核。
- 全系列共用同一视觉前缀，保证质感统一。
- 画面内不要文字：生成图里的中文几乎必然出错，标注一律交给图注和 SVG 图层。
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "assets"

API = "https://ark.cn-beijing.volces.com/api/plan/v3/images/generations"
MODELS = {
    "pro": "doubao-seedream-5.0-pro",
    "flash": "doubao-seedream-5.0-flash",
    "lite": "doubao-seedream-5.0-lite",
}

STYLE = ("写实纪实摄影风格，横向 16:9 构图，35mm 镜头，浅景深，侧逆光，"
         "暖色调但低饱和，真实职场质感，自然的皮肤纹理与环境细节。"
         "画面中绝对不要出现任何可读的文字、数字、字母、标志、logo 或可辨认的屏幕内容。")

FIGS = [
    {
        "id": "photo-1-01",
        "caption": "章首 · 周一 9:10，被周报困住的四十分钟",
        "prompt": (
            "清晨的中国一线城市写字楼内景。一位三十岁左右的女性行政专员坐在工位前，"
            "眉头微皱，面前一台大显示器和一台笔记本，桌面散落多摞不同部门的打印周报、"
            "彩色便利贴、保温杯。窗外清晨柔和光线透过百叶窗，空气中有细微浮尘。"
            "安静、略显疲惫，真实职场纪实感。" + STYLE),
    },
    {
        "id": "photo-1-02",
        "caption": "1.1 · 人肉接口：在系统之间来回搬运的人",
        "prompt": (
            "一位职场人抱着一摞文件夹在办公区走廊快步穿行，两侧是成排的显示器与打印机，"
            "桌上散落着纸张。人物略微失焦、环境清晰，传达反复搬运与忙碌的方向感。"
            "冷调环境与人物身上的暖光形成对比。" + STYLE),
    },
    {
        "id": "photo-1-03",
        "caption": "1.3 · 可控的执行力：把流程放进光里",
        "prompt": (
            "现代会议室里，两位管理者站在一块巨大的落地玻璃前，玻璃上用半透明的几何"
            "形状与线条勾出流程与分叉结构（只有抽象形状，没有任何文字或数字），"
            "午后光线穿过玻璃在地面投下规则的光斑。人物为背影，克制、笃定。" + STYLE),
    },
    {
        "id": "photo-1-04",
        "caption": "章末 · 同一张工位，从忙乱到从容",
        "prompt": (
            "傍晚的同一间办公室，同一位女性行政专员的工位已收拾整洁，桌面只留一杯咖啡"
            "和一支笔，显示器已熄屏，椅背上搭着外套。窗外是城市暮色与暖色灯光，"
            "安静、松弛，有一天的收束感。" + STYLE),
    },
]


def read_key() -> str:
    key = os.environ.get("ARK_API_KEY", "").strip()
    f = BASE / ".ark_key"
    if not key and f.is_file():
        key = f.read_text(encoding="utf-8").strip()
    if not key:
        sys.exit("未找到凭证：请设置 ARK_API_KEY，或写入 " + str(BASE / ".ark_key"))
    return key


def generate(key: str, model: str, prompt: str) -> bytes:
    body = {
        "model": model,
        "prompt": prompt,
        "size": "1.5K",
        "output_format": "jpeg",
        "response_format": "b64_json",
        "watermark": False,
    }
    req = urllib.request.Request(
        API,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + key},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read())

    item = (data.get("data") or [{}])[0]
    if item.get("b64_json"):
        return base64.b64decode(item["b64_json"])
    if item.get("url"):
        with urllib.request.urlopen(item["url"], timeout=180) as r:
            return r.read()
    raise RuntimeError("接口未返回图片: " + json.dumps(data, ensure_ascii=False)[:400])


def main() -> None:
    args = sys.argv[1:]
    if "--list" in args:
        for f in FIGS:
            print(f'  {f["id"]}  {f["caption"]}')
        return

    model_key = "pro"
    if "--model" in args:
        model_key = args[args.index("--model") + 1]
    model = MODELS.get(model_key, model_key)

    only = args[args.index("--only") + 1] if "--only" in args else None
    key = read_key()
    if not OUT.is_dir():
        OUT.mkdir(parents=True)

    todo = [f for f in FIGS if only is None or f["id"] == only]
    if not todo:
        sys.exit("没有匹配的图 id：" + str(only))

    done = 0
    for f in todo:
        print(f'→ 生成 {f["id"]}（{model}）…', flush=True)
        try:
            raw = generate(key, model, f["prompt"])
        except urllib.error.HTTPError as ex:
            msg = ex.read().decode("utf-8", "replace")
            print(f'   失败 HTTP {ex.code}: {msg[:400]}')
            if ex.code in (401, 403):
                print("   → 请确认：① 用的是 Agent Plan 专属 API Key；"
                      "② 端点带 /api/plan/v3；③ 套餐已包含该模型。")
            return
        dst = OUT / (f["id"] + ".jpg")
        dst.write_bytes(raw)
        kb = len(raw) / 1024
        done += 1
        print(f'   + {dst.relative_to(BASE)}  ({kb:.0f} KB)  {f["caption"]}')
        if kb > 900:
            print("   提示：单图偏大，阅读页 base64 内联后会显著变重。")

    print(f"\n完成 {done} 张，输出目录 {OUT}")


if __name__ == "__main__":
    main()
