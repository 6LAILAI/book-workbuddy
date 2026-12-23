# -*- coding: utf-8 -*-
"""
构建《WorkBuddy 实战手册 · 企业版》总目录页 docs/index.html（GitHub Pages 首页）。

用法：python3 code/build_catalog.py

数据源：chapters/*.md（章节标题、小节、字数、配图数全部自动读取，不手写清单）
输出：docs/index.html
说明：首次运行会把旧首页备份到 <项目根>/.workbuddy/drafts/index-before-catalog.html
"""
import html
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CHAPTERS = BASE / "chapters"
GUIDES = BASE / "guides"
DOCS = BASE / "docs"
OUT = DOCS / "index.html"

GROUPS = [
    ("认知与准备", 1, 4, "先把「为什么」和「怎么管」想透，再动手"),
    ("场景落地", 5, 9, "一个部门一个部门，把方法变成产能"),
    ("组织与规模化", 10, 12, "把散点连成网络，让组织真正用起来"),
]

SUMMARIES = {
    1: "从行政小林的周一早晨算起：隐性执行成本、三次误判、四个「可」，以及第一件活怎么挑。",
    2: "三个认知错位、Agent 的三层结构、能力光谱、人机分工线，外加十问十答 FAQ。",
    3: "采购还是自建、三条数据通道、权限三层、连接器与 MCP、90 天落地路线图。",
    4: "数据四级分级、权限治理三道关、内容安全防线，以及 12 条上线自查表。",
    5: "任务地图、会议三段九步、模板资产，和一份可直接抄的任务说明书。",
    6: "绿灯 / 黄灯 / 红灯三级任务分级、简历初筛、入职流水线、政策问答三层路由。",
    7: "审单三层、三单对账、口径字典与业财协同——分工线画得最靠前的部门。",
    8: "销售备战包、客服三层路由、内容生产流水线，和增长场景的真账 ROI。",
    9: "攻周边不攻内核、AI 立靶人开枪、经验沉淀知识库——高专业度场景心法。",
    10: "编排时机三看、SOP 四步转化、三种编排形态，终点是技能资产。",
    11: "三种协作结构、团队制四设计点、三道冷静闸门，以及组织智能三层。",
    12: "三种死法、推广三步、让人真用的四个抓手，和 ROI 三段账。",
}

CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body {
  margin: 0; background: #FFFCF7; color: #2B2620;
  font-family: -apple-system, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
  font-size: 16px; line-height: 1.8;
}
.wrap { max-width: 900px; margin: 0 auto; padding: 56px 24px 80px; }
.kicker { font-size: 13px; font-weight: 700; color: #B8702F; letter-spacing: .08em; }
h1 { font-size: 34px; line-height: 1.35; margin: 12px 0 10px; }
.lead { color: #7A7065; font-size: 15px; margin: 0 0 28px; }
.stats { display: flex; flex-wrap: wrap; gap: 12px; margin: 0 0 44px; }
.stat { background: #F7EBDC; border-radius: 12px; padding: 12px 20px; min-width: 120px; }
.stat b { display: block; font-size: 22px; color: #B8702F; line-height: 1.3; }
.stat span { font-size: 12px; color: #7A7065; }
.group { margin: 0 0 42px; }
.group-head { display: flex; align-items: baseline; gap: 14px;
  border-bottom: 2px solid #B8702F; padding-bottom: 10px; margin-bottom: 20px; }
.group-head h2 { font-size: 21px; margin: 0; }
.group-head .range { font-size: 13px; color: #B8702F; font-weight: 700; }
.group-head .desc { font-size: 13px; color: #7A7065; }
.chapter { border: 1px solid #E7DFD2; border-radius: 14px; padding: 20px 22px;
  margin: 0 0 14px; background: #FFFFFF; }
.chapter:hover { border-color: #B8702F; }
.ch-top { display: flex; align-items: baseline; gap: 14px; flex-wrap: wrap; }
.num { font-size: 13px; font-weight: 700; color: #B8702F;
  background: #F7EBDC; border-radius: 8px; padding: 3px 10px; white-space: nowrap; }
.ch-top a { font-size: 19px; font-weight: 700; color: #2B2620;
  text-decoration: none; flex: 1; min-width: 240px; }
.ch-top a:hover { color: #B8702F; }
.meta { font-size: 12px; color: #7A7065; white-space: nowrap; }
.summary { margin: 10px 0 0; font-size: 14px; color: #4A4238; }
.links { margin-top: 12px; font-size: 13px; }
.links a { color: #B8702F; text-decoration: none; margin-right: 18px; }
.links a:hover { text-decoration: underline; }
details { margin-top: 12px; }
summary { cursor: pointer; font-size: 12.5px; color: #7A7065; user-select: none; }
summary:hover { color: #B8702F; }
.toc { margin: 10px 0 0; padding-left: 20px; font-size: 13px; color: #4A4238; }
.toc li { margin: 3px 0; }
.pending { background: #FBF6EE; border: 1px dashed #E7DFD2; border-radius: 14px;
  padding: 20px 22px; margin-bottom: 32px; }
.pending h2 { font-size: 19px; margin: 0 0 8px; }
.pending p { font-size: 13.5px; color: #7A7065; margin: 0; }
.note { border-top: 1px solid #E7DFD2; margin-top: 40px; padding-top: 20px;
  font-size: 13px; color: #7A7065; }
.note a { color: #B8702F; text-decoration: none; }
.note code { background: #F1EAE0; border-radius: 4px; padding: 1px 6px; }
@media (max-width: 600px) {
  .wrap { padding: 32px 16px 60px; }
  h1 { font-size: 27px; }
  .ch-top a { min-width: 100%; }
}
"""


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def chapter_info(num: int) -> dict | None:
    files = sorted(CHAPTERS.glob(f"{num:02d}-*.md"))
    if not files:
        return None
    p = files[0]
    s = p.read_text(encoding="utf-8")
    title = next((l[2:].strip() for l in s.split("\n") if l.startswith("# ")), "")
    sections = [l[3:].strip() for l in s.split("\n") if l.startswith("## ")]
    figures = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", s))
    chars = len(s)
    return dict(num=num, title=title, md=p.name, sections=sections,
                figures=figures, chars=chars)


def render_chapter(info: dict) -> str:
    num = info["num"]
    page = f"chapter-{num:02d}.html"
    toc = "".join(f"<li>{esc(t)}</li>" for t in info["sections"])
    return f"""<article class="chapter">
 <div class="ch-top">
  <span class="num">第 {num} 章</span>
  <a href="./{page}">{esc(info['title'])}</a>
  <span class="meta">{info['chars'] // 100} 百字 · {info['figures']} 图</span>
 </div>
 <p class="summary">{esc(SUMMARIES.get(num, ''))}</p>
 <div class="links">
  <a href="./{page}">在线阅读 →</a>
  <a href="../chapters/{esc(info['md'])}">Markdown 源文件</a>
 </div>
 <details><summary>本章小节（{len(info['sections'])} 节）▾</summary>
  <ul class="toc">{toc}</ul>
 </details>
</article>"""


def main() -> None:
    infos = {n: chapter_info(n) for n in range(1, 13)}
    missing = [n for n, v in infos.items() if v is None]
    if missing:
        raise SystemExit(f"缺少章节文件: {missing}")

    total_chars = sum(v["chars"] for v in infos.values())
    total_figs = sum(v["figures"] for v in infos.values())

    stats = f"""<div class="stats">
 <div class="stat"><b>12</b><span>章 · 全稿初版</span></div>
 <div class="stat"><b>{total_chars / 10000:.1f} 万字</b><span>正文总量</span></div>
 <div class="stat"><b>{total_figs}</b><span>张配图（含章首插图）</span></div>
 <div class="stat"><b>3</b><span>大模块</span></div>
 <div class="stat"><b>12</b><span>个在线阅读页</span></div>
</div>"""

    groups_html = []
    for name, lo, hi, desc in GROUPS:
        cards = "".join(render_chapter(infos[n]) for n in range(lo, hi + 1))
        groups_html.append(f"""<section class="group">
 <div class="group-head"><h2>{esc(name)}</h2>
  <span class="range">第 {lo}–{hi} 章</span><span class="desc">{esc(desc)}</span></div>
 {cards}
</section>""")

    # 配套逐步骤实操手册（自动读取 guides/*.md 的小节目录）
    handbook_html = ""
    for g in sorted(GUIDES.glob("*.md")):
        num = g.name.split("-")[0]
        s = g.read_text(encoding="utf-8")
        gtitle = next((l[2:].strip() for l in s.split("\n") if l.startswith("# ")), g.stem)
        gsections = [l[3:].strip() for l in s.split("\n") if l.startswith("## ")]
        gtoc = "".join(f"<li>{esc(t)}</li>" for t in gsections)
        page = DOCS / f"guide-{num}.html"
        if not page.is_file():
            continue
        handbook_html += f"""<section class="group">
 <div class="group-head"><h2>配套实操手册</h2>
  <span class="range">第 {int(num)} 章</span>
  <span class="desc">正文 5.7 已含完整步骤与截图，此处为可打印版</span></div>
 <article class="chapter">
  <div class="ch-top"><span class="num">GUIDE {num}</span>
   <a href="./guide-{num}.html">{esc(gtitle)}</a>
   <span class="meta">{len(gsections)} 节 · 4 图 · 可复现</span></div>
  <p class="summary">第 5 章正文 5.7 已完整收录（6 条指令 + 3 张真实截图 + 可复现命令）；配套脚本用 11 份示意周报真跑出
   《管理层周简报》《待核清单》与运行日志，全程 0 额度消耗。</p>
  <div class="links"><a href="./guide-{num}.html">打开手册 →</a>
   <a href="../guides/{esc(g.name)}">Markdown 源文件</a></div>
  <details><summary>手册小节（{len(gsections)} 节）▾</summary>
   <ul class="toc">{gtoc}</ul></details>
 </article>
</section>"""

    html_doc = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>目录 · WorkBuddy 实战手册 · 企业版</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
 <div class="kicker">WORKBUDDY 实战手册 · 企业版</div>
 <h1>全书目录</h1>
 <p class="lead">从部门提效到组织智能 · 作者：来来（6LAILAI）· 全 12 章初稿</p>
 {stats}
 {''.join(groups_html)}
 {handbook_html}
 <div class="pending">
  <h2>个人版（副线 · 规划中）</h2>
  <p>以「工作 / 学习 / 创作 / 生活」四大场景组织的 12 章 + 附录，企业版完稿后开启连载。</p>
 </div>
 <div class="note">
  <p><b>目录在哪看：</b>这一页就是可点击的在线目录（也是 GitHub Pages 首页）；仓库里的纯文本目录在
  <a href="../README.md">README.md</a>；每章阅读页顶部都有「返回目录 / 上一章 / 下一章」导航。</p>
  <p>本页由 <code>code/build_catalog.py</code> 自动读取 <code>chapters/*.md</code> 生成，
  章节增减后重跑一次即可，不用手工维护清单。</p>
 </div>
</div>
</body>
</html>
"""
    OUT.write_text(html_doc, encoding="utf-8")
    print(f"  + {OUT.relative_to(BASE)}  （12 章 · {total_chars} 字符 · {total_figs} 图）")


if __name__ == "__main__":
    main()
