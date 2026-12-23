# -*- coding: utf-8 -*-
"""
把 chapters/ 下的章节 Markdown 构建成 docs/ 阅读页 HTML。

用法：
    python3 code/build_reading_page.py chapters/01-why-enterprise-needs-agent.md

输出：
    docs/chapter-01.html（编号取自文件名前缀）

特性：
- 支持：h1-h3、段落、有序/无序列表、引用块、表格、分隔线、
  行内 **加粗** / *斜体* / `代码`；
- 配图：`![alt](../assets/xxx.svg)` 会把 SVG 文件内容直接内联进页面，
  并把紧随其后的整行斜体图注合并为 figcaption；
  内联后不依赖任何相对路径，本地预览 / 浏览器 / GitHub Pages 均可直接显示；
- 后续章节沿用：写好 md 后跑一次本脚本即可。
"""
import base64
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body {
  margin: 0; background: #FFFCF7; color: #2B2620;
  font-family: -apple-system, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
  font-size: 16px; line-height: 1.85;
}
main { max-width: 760px; margin: 0 auto; padding: 48px 24px 80px; }
.book-tag { font-size: 13px; font-weight: 600; color: #B8702F; letter-spacing: .05em; }
h1 { font-size: 30px; line-height: 1.4; margin: 10px 0 8px; }
h2 { font-size: 21px; margin: 44px 0 12px; padding-top: 18px; border-top: 1px solid #E7DFD2; }
h3 { font-size: 17px; margin: 28px 0 8px; }
p { margin: 12px 0; }
blockquote {
  margin: 16px 0; padding: 12px 18px;
  border-left: 3px solid #B8702F; background: #F7EBDC; border-radius: 0 10px 10px 0;
}
blockquote p { margin: 6px 0; }
table { border-collapse: collapse; width: 100%; margin: 16px 0; font-size: 14.5px; }
th, td { border: 1px solid #E7DFD2; padding: 8px 12px; text-align: left; vertical-align: top; }
th { background: #F7EBDC; font-weight: 600; white-space: nowrap; }
tr:nth-child(even) td { background: #FBF6EE; }
ul, ol { margin: 12px 0; padding-left: 26px; }
li { margin: 6px 0; }
hr { border: 0; border-top: 1px solid #E7DFD2; margin: 36px 0; }
code {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: .9em; background: #F1EAE0; border-radius: 4px; padding: 1px 6px;
}
figure { margin: 26px 0; }
figure svg { max-width: 100%; height: auto; display: block; margin: 0 auto;
  border: 1px solid #E7DFD2; border-radius: 12px; background: #FFFCF7; }
figcaption { text-align: center; font-size: 13px; color: #7A7065; margin-top: 10px; }
footer { max-width: 760px; margin: 0 auto; padding: 0 24px 56px;
  font-size: 13px; color: #7A7065; }
footer a { color: #B8702F; text-decoration: none; }
.topnav { max-width: 760px; margin: 0 auto; padding: 20px 24px 0;
  font-size: 13px; display: flex; flex-wrap: wrap; gap: 16px; align-items: center; }
.topnav a { color: #B8702F; text-decoration: none; }
.topnav a:hover { text-decoration: underline; }
.topnav .cur { color: #7A7065; margin-left: auto; }
.bottomnav { max-width: 760px; margin: 0 auto; padding: 0 24px 28px;
  font-size: 13.5px; display: flex; justify-content: space-between; gap: 16px; }
.bottomnav a { color: #B8702F; text-decoration: none; }
.bottomnav a:hover { text-decoration: underline; }
.bottomnav .disabled { color: #B9AFA1; }
"""


def inline(s: str) -> str:
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def embed_figure(rel: str, alt: str, caption: str | None) -> str:
    """按扩展名分派：SVG 直接内联；位图转 base64 data URI（保证任何预览环境都能显示）。"""
    p = (BASE / "chapters" / rel).resolve()
    if not p.is_file():
        raise FileNotFoundError(f"配图不存在: {p}")
    suffix = p.suffix.lower()
    if suffix == ".svg":
        svg = p.read_text(encoding="utf-8").strip()
        svg = re.sub(
            r"<svg ",
            '<svg style="max-width:100%;height:auto;display:block;margin:0 auto" ',
            svg, count=1)
        media = svg
    else:
        mime = {".png": "image/png", ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(suffix)
        if mime is None:
            raise ValueError(f"不支持的配图格式: {p}")
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        media = (f'<img src="data:{mime};base64,{b64}" alt="{alt}" '
                 f'style="max-width:100%;height:auto;display:block;margin:0 auto;'
                 f'border:1px solid #E7DFD2;border-radius:12px">')
    cap = f"<figcaption>{inline(caption)}</figcaption>" if caption else ""
    return f"<figure>{media}{cap}</figure>"


def is_caption_line(s: str) -> bool:
    return bool(re.fullmatch(r"\*[^*]+\*", s.strip()))


def build_table(lines: list[str]) -> str:
    def cells(row: str) -> list[str]:
        return [inline(c.strip()) for c in row.strip().strip("|").split("|")]
    header = cells(lines[0])
    body = [cells(r) for r in lines[2:]]
    th = "".join(f"<th>{c}</th>" for c in header)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"


def md_to_html(md_text: str) -> str:
    lines = md_text.split("\n")
    out: list[str] = []
    i, n = 0, len(lines)
    h1_seen = False
    while i < n:
        raw = lines[i]
        s = raw.strip()

        if not s:
            i += 1
            continue

        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            level, text = len(m.group(1)), inline(m.group(2))
            if level == 1 and not h1_seen:
                out.append(f'<div class="book-tag">WorkBuddy 实战手册 · 企业版连载</div>')
                out.append(f"<h1>{text}</h1>")
                h1_seen = True
            else:
                out.append(f"<h{level}>{text}</h{level}>")
            i += 1
            continue

        if s == "---":
            out.append("<hr>")
            i += 1
            continue

        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", s)
        if m:
            alt, rel = m.group(1), m.group(2)
            caption = None
            j = i + 1
            while j < n and not lines[j].strip():   # 跳过图片与图注之间的空行
                j += 1
            if j < n and is_caption_line(lines[j]):
                caption = lines[j].strip().strip("*")
                i = j
            out.append(embed_figure(rel, alt, caption))
            i += 1
            continue

        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            paras = "".join(
                f"<p>{inline(p)}</p>" for p in buf if p)
            out.append(f"<blockquote>{paras}</blockquote>")
            continue

        if s.startswith("|"):
            buf = []
            while i < n and lines[i].strip().startswith("|"):
                buf.append(lines[i].strip())
                i += 1
            out.append(build_table(buf))
            continue

        if re.match(r"^\d+\.\s+", s):
            buf = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                buf.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            items = "".join(f"<li>{inline(t)}</li>" for t in buf)
            out.append(f"<ol>{items}</ol>")
            continue

        if s.startswith("- "):
            buf = []
            while i < n and lines[i].strip().startswith("- "):
                buf.append(lines[i].strip()[2:])
                i += 1
            items = "".join(f"<li>{inline(t)}</li>" for t in buf)
            out.append(f"<ul>{items}</ul>")
            continue

        out.append(f"<p>{inline(s)}</p>")
        i += 1

    return "\n".join(out)


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("用法: python3 code/build_reading_page.py chapters/<章节>.md")
    src = Path(sys.argv[1]).resolve()
    if not src.is_file():
        sys.exit(f"找不到章节文件: {src}")

    num = src.name.split("-")[0]            # "01-xxx.md" -> "01"
    n = int(num)
    title = ""
    for line in src.read_text(encoding="utf-8").split("\n"):
        if line.startswith("# "):
            title = line[2:].strip()
            break

    prev_link = (f'<a href="./chapter-{n - 1:02d}.html">← 上一章</a>'
                 if n > 1 else '<span class="disabled">← 已是第一章</span>')
    next_link = (f'<a href="./chapter-{n + 1:02d}.html">下一章 →</a>'
                 if n < 12 else '<span class="disabled">已是最后一章 →</span>')
    topnav = (f'<nav class="topnav"><a href="./index.html">☰ 全书目录</a>'
              f'{prev_link}{next_link}<span class="cur">企业版 · 第 {n} / 12 章</span></nav>')
    bottomnav = f'<nav class="bottomnav">{prev_link}<a href="./index.html">返回目录</a>{next_link}</nav>'

    body = md_to_html(src.read_text(encoding="utf-8"))
    html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · WorkBuddy 实战手册</title>
<style>{CSS}</style>
</head>
<body>
{topnav}
<main>
{body}
</main>
{bottomnav}
<footer>
<p>《WorkBuddy 实战手册》企业版连载 · 作者 来来（6LAILAI）·
<a href="./index.html">← 返回书首页</a> ·
<a href="https://github.com/6LAILAI/book-workbuddy">GitHub 仓库</a></p>
</footer>
</body>
</html>
"""
    out_dir = BASE / "docs"
    if not out_dir.is_dir():
        out_dir.mkdir(parents=True)
    out = out_dir / f"chapter-{num}.html"
    out.write_text(html, encoding="utf-8")

    figures = html.count("<figure>")
    print(f"  + {out.relative_to(BASE)}  （内联配图 {figures} 张）")


if __name__ == "__main__":
    main()
