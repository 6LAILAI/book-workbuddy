# -*- coding: utf-8 -*-
"""把 guides/ 下的逐步骤实操手册构建成 docs/guide-XX.html 阅读页。

用法：python3 code/build_handbook_page.py [guides/05-weekly-report-from-zero.md]
输出：docs/guide-05.html

复用 build_reading_page.py 的排版与图片内联逻辑（SVG 内联 / 位图 base64），
额外把 Markdown 链接转成 <a>，并加上返回目录的导航条。
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_reading_page as brp  # noqa: E402

BASE = Path(__file__).resolve().parent.parent


def md_links(md: str) -> str:
    """把 [文字](链接) 转成 <a>，不影响 ![]() 图片语法。"""
    return re.sub(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)",
                  r'<a href="\2">\1</a>', md)


def main() -> None:
    args = sys.argv[1:]
    src = Path(args[0]).resolve() if args else \
        BASE / "guides" / "05-weekly-report-from-zero.md"
    if not src.is_file():
        raise SystemExit(f"找不到手册: {src}")

    num = src.name.split("-")[0]
    md = src.read_text(encoding="utf-8")
    title = next((l[2:].strip() for l in md.split("\n") if l.startswith("# ")), "实操手册")
    body = brp.md_to_html(md_links(md))

    topnav = ('<nav class="topnav"><a href="./index.html">☰ 全书目录</a>'
              '<a href="./chapter-05.html">← 第 5 章正文</a>'
              f'<span class="cur">配套实操手册 · {num}</span></nav>')
    html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · WorkBuddy 实战手册</title>
<style>{brp.CSS}</style>
</head>
<body>
{topnav}
<main>
{body}
</main>
<footer>
<p>《WorkBuddy 实战手册》企业版 · 第 5 章配套实操手册 ·
<a href="./index.html">← 返回书首页</a></p>
</footer>
</body>
</html>
"""
    out = BASE / "docs" / f"guide-{num}.html"
    out.write_text(html, encoding="utf-8")
    print(f"  + {out.relative_to(BASE)}  （内联配图 {html.count('<figure>')} 张，"
          f"{len(html.encode('utf-8')) / 1024:.0f} KB）")


if __name__ == "__main__":
    main()
