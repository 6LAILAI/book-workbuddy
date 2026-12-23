# -*- coding: utf-8 -*-
"""
生成《WorkBuddy 实战手册 · 企业版》第 1 章配图（纯静态 SVG）。

输出：../assets/fig-1-1.svg ~ fig-1-8.svg
运行：python3 code/gen_chapter_figures.py

约定：
- 所有样式内联，无外链 CSS / JS / 字体文件，可直接被 GitHub、
  GitHub Pages、本地 Markdown 预览渲染；
- 画布统一 880px 宽，浅色底 + 深色文字，深浅主题下都清晰；
- 视觉规范集中在本文件顶部常量，后续章节加图直接复用 helper。
"""
from pathlib import Path
from html import escape
import math
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "assets"
OUT.mkdir(parents=True, exist_ok=True)

W = 880
FONT = "-apple-system, 'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
BG = "#FFFCF7"
CARD = "#FFFFFF"
LINE = "#E7DFD2"
INK = "#2B2620"
SUB = "#7A7065"
GOLD = "#B8702F"
GOLDL = "#F7EBDC"
BLUE = "#5B7C8D"
BLUEL = "#EAF1F3"
RED = "#B95843"
REDL = "#F8E9E4"
GREEN = "#71854C"
GREENL = "#EEF2E4"
WHITE = "#FFFFFF"


def e(s):
    return escape(str(s))


def rect(x, y, w, h, fill=CARD, stroke=LINE, r=12, lw=1.4, dash=None):
    s = "" if stroke is None else f' stroke="{stroke}" stroke-width="{lw}"'
    d = "" if dash is None else f' stroke-dasharray="{dash}"'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}"{s}{d}/>')


def txt(x, y, s, size=16, color=INK, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'fill="{color}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{e(s)}</text>')


def line(x1, y1, x2, y2, color=LINE, lw=1.4, dash=None):
    d = "" if dash is None else f' stroke-dasharray="{dash}"'
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{color}" stroke-width="{lw}"{d}/>')


def arrow(x1, y1, x2, y2, color=GOLD, lw=2, dash=None, head=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    ex = x2 - head * 0.75 * math.cos(ang)
    ey = y2 - head * 0.75 * math.sin(ang)
    d = "" if dash is None else f' stroke-dasharray="{dash}"'
    seg = (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
           f'stroke="{color}" stroke-width="{lw}" stroke-linecap="round"{d}/>')
    p2 = (x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45))
    p3 = (x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45))
    tri = (f'<polygon points="{x2:.1f},{y2:.1f} {p2[0]:.1f},{p2[1]:.1f} '
           f'{p3[0]:.1f},{p3[1]:.1f}" fill="{color}"/>')
    return seg + tri


def circle(cx, cy, r, fill, stroke=None, lw=1.4):
    s = "" if stroke is None else f' stroke="{stroke}" stroke-width="{lw}"'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{s}/>'


def head(kicker, title):
    return (txt(48, 40, kicker, 13, GOLD, 700)
            + txt(48, 72, title, 23, INK, 700)
            + line(48, 90, W - 48, 90))


def wrap(h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" '
            f'width="{W}" height="{h}" role="img" aria-label="{e(title)}">\n'
            f'<title>{e(title)}</title>\n'
            + rect(0, 0, W, h, BG, None, 0)
            + "\n" + body + "\n</svg>\n")


def fig_1_1():
    """图 1-1 隐性执行成本：月度耗时条形图。"""
    h = 360
    data = [("汇总部门周报", 3), ("合同信息录入台账", 10),
            ("跨系统数据核对", 10), ("会议纪要整理分发", 6)]
    b = [head("图 1-1 · 成本结构", "隐性执行成本：一个月约 29 小时去哪了")]
    x0, scale = 280, 42
    for i, (name, v) in enumerate(data):
        y = 124 + i * 50
        b.append(txt(48, y + 22, name, 16, INK, 600))
        bw = v * scale
        b.append(rect(x0, y, bw, 30, GOLD, None, 7))
        b.append(txt(x0 + bw + 14, y + 22, f"{v} 小时", 15, GOLD, 700))
    b.append(line(48, 326, W - 48, 326))
    b.append(txt(48, 350,
                 "合计 ≈ 29 小时 / 月，约等于一个人不吃不喝干 4 个工作日（示意数据）",
                 15, SUB, 500))
    return wrap(h, "".join(b), "隐性执行成本构成")


def fig_1_2():
    """图 1-2 人肉接口：系统之间的缝隙靠人搬运。"""
    h = 400
    names = ["OA / 审批", "CRM / 客户", "文档 / 周报", "财务 / 台账"]
    xs = [60, 257, 454, 650]
    w = 170
    b = [head("图 1-2 · 核心概念", "人肉接口：系统越多，缝隙越多")]
    for x, n in zip(xs, names):
        b.append(rect(x, 120, w, 64, CARD, LINE, 12))
        b.append(txt(x + w / 2, 159, n, 16, INK, 600, "middle"))
    for x in xs:
        b.append(line(x + w / 2, 184, 440, 250, BLUE, 1.6, "5 5"))
    b.append(rect(280, 250, 320, 82, GOLDL, GOLD, 14, 2))
    b.append(txt(440, 283, "人 · 手动搬运", 19, GOLD, 700, "middle"))
    b.append(txt(440, 310, "复制粘贴 / 格式对齐 / 人工核对 / 重新录入",
                 13, SUB, 400, "middle"))
    b.append(rect(48, 348, W - 96, 40, GOLDL, None, 10))
    b.append(txt(66, 374,
                 "系统越多 → 缝隙越多 → 人成了系统之间唯一的「连接器」",
                 15, INK, 600))
    return wrap(h, "".join(b), "人肉接口示意")


def fig_1_3():
    """图 1-3 遇到例外时，Chatbot / RPA / Agent 的差别。"""
    h = 400
    b = [head("图 1-3 · 三者对比", "遇到例外时，三者的差别最明显")]
    b.append(rect(48, 108, W - 96, 44, BLUEL, None, 10))
    b.append(txt(66, 136,
                 "例外触发：这周多了一个部门，附件格式也换了，字段还少了一个",
                 15, INK, 600))
    cols = [
        ("聊天机器人 Chatbot", BLUEL, BLUE, "继续生成一段话", "结果不进入任何业务系统", "不接触业务"),
        ("流程自动化 RPA", REDL, RED, "报错 → 停下 → 等人", "例外越多，人工兜底越多", "依赖人救场"),
        ("AI 智能体 Agent", GOLDL, GOLD, "判断 → 绕行 / 请求确认", "把不确定的部分交回给人", "闭环可继续"),
    ]
    for i, (name, bg, fg, r1, r2, tag) in enumerate(cols):
        x = 48 + i * 266
        b.append(rect(x, 168, 250, 164, bg, fg, 14, 1.8))
        b.append(txt(x + 20, 200, name, 16, fg, 700))
        b.append(line(x + 20, 214, x + 230, 214, fg, 1))
        b.append(txt(x + 20, 250, r1, 17, INK, 700))
        b.append(txt(x + 20, 282, r2, 13, SUB))
        b.append(rect(x + 20, 298, 92, 24, fg, None, 8))
        b.append(txt(x + 66, 315, tag, 12, WHITE, 700, "middle"))
    b.append(txt(48, 368,
                 "分水岭不是「会不会答」，而是「能不能在业务里把活干完、并在没把握时交回给人」",
                 15, SUB, 500))
    return wrap(h, "".join(b), "Chatbot RPA Agent 遇例外对比")


def fig_1_4():
    """图 1-4 智能体六步闭环 + 交回人确认的回环。"""
    h = 400
    steps = ["理解目标", "拆解步骤", "调用工具", "执行", "校验结果", "交付"]
    xs = [49 + i * 134 for i in range(6)]
    nw = 112
    b = [head("图 1-4 · 工作闭环", "智能体的六步闭环：会干活，还要会交回判断权")]
    for i, (x, s) in enumerate(zip(xs, steps)):
        hot = i in (4, 5)
        b.append(rect(x, 128, nw, 78,
                      GOLDL if hot else CARD, GOLD if hot else LINE, 12, 1.8))
        b.append(txt(x + nw / 2, 158, str(i + 1), 13, GOLD, 700, "middle"))
        b.append(txt(x + nw / 2, 182, s, 16, INK, 700, "middle"))
        if i < 5:
            b.append(arrow(x + nw + 2, 167, xs[i + 1] - 4, 167, GOLD, 2))
    cx = xs[4] + nw / 2
    dx = xs[1] + nw / 2
    b.append(rect(290, 252, 300, 62, REDL, RED, 12, 1.6))
    b.append(txt(440, 278, "发现异常 / 不确定", 16, RED, 700, "middle"))
    b.append(txt(440, 301, "→ 交回人确认，再回到拆解步骤重试",
                 13, SUB, 400, "middle"))
    b.append(arrow(cx, 206, cx, 250, RED, 1.8, "5 4"))
    b.append(line(290, 283, dx, 283, RED, 1.8, "5 4"))
    b.append(arrow(dx, 283, dx, 210, RED, 1.8, "5 4"))
    b.append(txt(48, 356,
                 "能干活不稀奇；知道自己哪里可能没干对、并把判断权交回给人，才敢放进业务里",
                 15, SUB, 500))
    return wrap(h, "".join(b), "智能体六步闭环")


def fig_1_5():
    """图 1-5 组织级执行力的四个「可」。"""
    h = 400
    items = [
        ("可授权", "谁能调用、能碰哪些数据，边界先画好"),
        ("可追溯", "每步操作与依据都能回查、能定位"),
        ("可复用", "一处沉淀成模板，全公司直接套用"),
        ("可交接", "人换了，能力还留在组织里"),
    ]
    pos = [(60, 118), (450, 118), (60, 228), (450, 228)]
    b = [head("图 1-5 · 验收标准", "组织级执行力的四个「可」")]
    for i, ((t, d), (x, y)) in enumerate(zip(items, pos)):
        b.append(rect(x, y, 370, 96, CARD, LINE, 14))
        b.append(circle(x + 44, y + 48, 22, GOLDL))
        b.append(txt(x + 44, y + 54, str(i + 1), 16, GOLD, 700, "middle"))
        b.append(txt(x + 82, y + 42, t, 18, INK, 700))
        b.append(txt(x + 82, y + 70, d, 13, SUB))
    b.append(rect(48, 344, W - 96, 42, GOLDL, None, 10))
    b.append(txt(66, 371,
                 "判断标准：写不进岗位说明书的事，大概率也交不出去给智能体",
                 15, INK, 600))
    return wrap(h, "".join(b), "四个可")


def fig_1_6():
    """图 1-6 四道筛子：从 5 件候选任务收敛到第一件。"""
    h = 470
    layers = [
        ("候选任务清单", "5 件", 720, "#FBF4EA", INK),
        ("筛子 1 · 高频", "剩 4 件", 620, "#F7EBDC", INK),
        ("筛子 2 · 输入输出明确", "剩 3 件", 540, "#F2DFC6", INK),
        ("筛子 3 · 跨系统", "剩 2 件", 460, "#E7C79C", INK),
        ("筛子 4 · 有规则有例外", "1 件 · 汇总周报", 400, GOLD, WHITE),
    ]
    b = [head("图 1-6 · 选型方法", "四道筛子：从 5 件候选任务到第一件事")]
    for i, (name, right, w, fill, fg) in enumerate(layers):
        y = 112 + i * 66
        x = (W - w) / 2
        b.append(rect(x, y, w, 54, fill, None, 10))
        b.append(txt(x + 22, y + 34, name, 16, fg, 700))
        b.append(txt(x + w - 22, y + 34, right, 15, fg, 700, "end"))
    b.append(txt(48, 452,
                 "先小后大、先内后外：第一件要小到一周能跑通，又要高频到每周都被看见",
                 15, SUB, 500))
    return wrap(h, "".join(b), "四道筛子漏斗")


def fig_1_7():
    """图 1-7 优先级矩阵：先做 / 第二批 / 暂缓 / 别碰。"""
    h = 420
    b = [head("图 1-7 · 优先级", "先做什么、暂缓什么：一张矩阵说清")]
    quads = [
        (140, 112, 330, 124, REDL, RED,
         "暂缓 · 高频但边界模糊", "自动回复客户投诉（3 分）"),
        (470, 112, 330, 124, GREENL, GREEN,
         "第一件就做 · 高频 + 清晰", "汇总 12 个部门周报（8 分）"),
        (140, 236, 330, 124, "#F4F1EB", SUB,
         "别碰 · 低频 + 边界模糊", "一次性任务 / 纯判断"),
        (470, 236, 330, 124, BLUEL, BLUE,
         "第二批 · 边界清晰低频次", "合同信息录入台账（6 分）"),
    ]
    for x, y, w, hh, fill, fg, t, d in quads:
        b.append(rect(x, y, w, hh, fill, fg, 12, 1.4))
        b.append(txt(x + 20, y + 50, t, 16, fg, 700))
        b.append(txt(x + 20, y + 84, d, 14, INK))
    b.append(txt(48, 150, "频次高", 13, SUB, 600))
    b.append(txt(48, 200, "↑", 20, SUB, 600))
    b.append(txt(48, 282, "频次低", 13, SUB, 600))
    b.append(txt(470, 392, "任务可控性 / 边界清晰度：低  →  高",
                 14, SUB, 600, "middle"))
    return wrap(h, "".join(b), "优先级矩阵")


def fig_1_8():
    """图 1-8 企业版 12 章路线图，标出当前第 1 章。"""
    h = 340
    groups = [
        (48, "认知与准备", "第 1–4 章", ["1", "2", "3", "4"]),
        (315, "场景落地", "第 5–9 章", ["5", "6", "7", "8", "9"]),
        (582, "组织与规模化", "第 10–12 章 + 附录", ["10", "11", "12"]),
    ]
    b = [head("图 1-8 · 全书地图", "企业版 12 章路线图：我们在第一站")]
    for gi, (x, name, sub, nums) in enumerate(groups):
        b.append(rect(x, 126, 240, 132, CARD, LINE, 14))
        b.append(txt(x + 20, 156, name, 17, INK, 700))
        b.append(txt(x + 20, 178, sub, 13, SUB))
        for i, n in enumerate(nums):
            cx = x + 34 + i * 44
            active = (gi == 0 and i == 0)
            b.append(circle(cx, 218, 16, GOLD if active else GOLDL))
            b.append(txt(cx, 223, n, 13, WHITE if active else GOLD, 700, "middle"))
        if gi == 0:
            b.append(rect(x + 12, 236, 56, 20, GOLD, None, 8))
            b.append(txt(x + 40, 250, "当前", 11, WHITE, 700, "middle"))
    b.append(arrow(290, 192, 311, 192, GOLD, 2))
    b.append(arrow(557, 192, 578, 192, GOLD, 2))
    b.append(rect(48, 282, W - 96, 40, GOLDL, None, 10))
    b.append(txt(66, 308,
                 "第 1 章先把「为什么」想透；第 2 章做认知对齐，第 3 章起进入部署与落地",
                 15, INK, 600))
    return wrap(h, "".join(b), "企业版路线图")


def main():
    figs = [
        ("fig-1-1.svg", fig_1_1, "隐性执行成本构成"),
        ("fig-1-2.svg", fig_1_2, "人肉接口示意"),
        ("fig-1-3.svg", fig_1_3, "三者遇例外对比"),
        ("fig-1-4.svg", fig_1_4, "智能体六步闭环"),
        ("fig-1-5.svg", fig_1_5, "四个可"),
        ("fig-1-6.svg", fig_1_6, "四道筛子漏斗"),
        ("fig-1-7.svg", fig_1_7, "优先级矩阵"),
        ("fig-1-8.svg", fig_1_8, "企业版路线图"),
    ]
    for fn, fn_build, title in figs:
        content = fn_build()
        ET.fromstring(content)  # XML 合法性自检
        p = OUT / fn
        p.write_text(content, encoding="utf-8")
        print("  +", p.relative_to(BASE), f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张配图，输出目录：{OUT}")


if __name__ == "__main__":
    main()
