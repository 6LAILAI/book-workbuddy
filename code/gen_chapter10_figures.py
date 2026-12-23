# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 10 章配图（纯静态 SVG）。

输出：../assets/fig-10-1.svg ~ fig-10-3.svg
运行：python3 code/gen_chapter10_figures.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_chapter_figures import (  # noqa: E402
    W, CARD, LINE, INK, SUB, GOLD, GOLDL, BLUE, BLUEL, RED, REDL,
    GREEN, GREENL, WHITE, e, rect, txt, line, arrow, circle, head, wrap,
    OUT,
)

import xml.etree.ElementTree as ET  # noqa: E402


def fig_10_1():
    """编排时机三看。"""
    h = 380
    b = [head("图 10-1 · 编排时机", "三看：串接价值 > 维护成本，才连线")]
    cards = [
        (48, "一看 · 串接价值", "任务间靠人肉接力吗？", "每天 30 分钟 → 编；每周 5 分钟 → 别", GOLDL, GOLD),
        (315, "二看 · 例外密度", "流程段例外率高吗？", "低于 20% 适合编排；高段留对话式", BLUEL, BLUE),
        (582, "三看 · 维护成本", "流程改一次多贵？", "节点超 10 个必须拆成两条", REDL, RED),
    ]
    for x, t, d1, d2, bg, fg in cards:
        b.append(rect(x, 110, 250, 176, CARD, fg, 14, 1.6))
        b.append(rect(x, 110, 250, 34, bg, None, 14))
        b.append(rect(x, 110, 160, 34, bg, None, 0))
        b.append(txt(x + 16, 133, t, 14, fg, 700))
        b.append(txt(x + 18, 170, d1, 13, INK, 600))
        b.append(txt(x + 18, 204, d2, 12, SUB, 500))
    b.append(rect(48, 306, W - 96, 52, GOLDL, None, 10))
    b.append(txt(66, 328, "时序铁律：先散点后连线——只编排跑稳一个月以上的成熟任务", 14, INK, 600))
    b.append(txt(66, 350, "用不熟的零件拼流水线，出问题都不知道是哪个零件的锅", 12, SUB, 500))
    return wrap(h, "".join(b), "编排时机三看")


def fig_10_2():
    """SOP 四步转化法。"""
    h = 400
    b = [head("图 10-2 · 转化方法", "SOP 四步转化：以月度供应商对账为例")]
    steps = [
        (48, "① 画流程", "含 SOP 没写的催办补数", GOLDL, GOLD),
        (270, "② 标分工线", "每步标 AI / 人各干什么", BLUEL, BLUE),
        (492, "③ 定数据通道", "每步输入输出在哪个系统", GREENL, GREEN),
        (714, "④ 拆例外", "逾期 / 口径不符 / 超阈值", REDL, RED),
    ]
    for x, t, d, bg, fg in steps:
        b.append(rect(x, 110, 118, 130, CARD, fg, 12, 1.6))
        b.append(rect(x, 110, 118, 32, bg, None, 12))
        b.append(rect(x, 110, 60, 32, bg, None, 0))
        b.append(txt(x + 59, 132, t, 12.5, fg, 700, "middle"))
        b.append(txt(x + 59, 170, d, 11, INK, 500, "middle"))
        if x < 714:
            b.append(arrow(x + 118, 175, x + 122, 175, GOLD, 2))
    b.append(rect(48, 262, W - 96, 76, GOLDL, GOLD, 12, 1.4))
    b.append(txt(66, 290, "转化结果：7 个自动化节点 + 4 个人工关卡的对账流程", 14.5, INK, 700))
    b.append(txt(66, 316, "对账周期 5 天 → 1 天，全程留痕", 13, GOLD, 700))
    b.append(txt(66, 344,
                 "第一步最扎心：真实流程比 SOP 长得多——催办、补数据、口头确认都要画出来",
                 13, SUB, 500))
    return wrap(h, "".join(b), "SOP 四步转化法")


def fig_10_3():
    """编排三形态。"""
    h = 460
    b = [head("图 10-3 · 三种形态", "按例外密度选：流水线 / 对话串联 / 混合式")]
    # 形态一：固定流水线
    b.append(txt(48, 132, "① 固定流水线", 14, GREEN, 700))
    b.append(txt(230, 132, "例外率低 · 频率固定（月度对账）", 12, SUB, 500))
    nodes = ["触发", "拉数", "匹配", "差异清单", "报告"]
    for i, n in enumerate(nodes):
        x = 48 + i * 92
        b.append(rect(x, 144, 78, 36, GREENL, GREEN, 8, 1.2))
        b.append(txt(x + 39, 167, n, 11.5, GREEN, 700, "middle"))
        if i < 4:
            b.append(arrow(x + 78, 162, x + 92, 162, GREEN, 1.6))
    # 形态二：对话式
    b.append(txt(48, 232, "② 对话式串联", 14, GOLD, 700))
    b.append(txt(230, 232, "例外多 · 人判断节奏（专项尽调）· 最佳起步", 12, SUB, 500))
    b.append(rect(48, 244, 170, 60, GOLDL, GOLD, 10, 1.2))
    b.append(txt(133, 270, "对话「先跑 A 再跑 B」", 12, GOLD, 700, "middle"))
    b.append(txt(133, 292, "结果给我，我来定下一步", 11, INK, 500, "middle"))
    b.append(arrow(218, 274, 252, 274, GOLD, 1.8))
    for i, n in enumerate(["任务 A", "任务 B", "任务 C"]):
        x = 252 + i * 118
        b.append(rect(x, 252, 100, 44, CARD, LINE, 10))
        b.append(txt(x + 50, 279, n, 12, INK, 700, "middle"))
        if i < 2:
            b.append(arrow(x + 100, 274, x + 118, 274, GOLD, 1.6))
    # 形态三：混合式
    b.append(txt(48, 344, "③ 混合式", 14, BLUE, 700))
    b.append(txt(180, 344, "主干自动 + 例外转对话（多数真实 SOP）", 12, SUB, 500))
    b.append(rect(48, 356, 240, 40, BLUEL, BLUE, 10, 1.2))
    b.append(txt(168, 381, "主干自动执行", 12, BLUE, 700, "middle"))
    b.append(arrow(288, 376, 322, 376, BLUE, 1.8))
    b.append(rect(322, 356, 150, 40, REDL, RED, 10, 1.2))
    b.append(txt(397, 381, "遇到例外", 12, RED, 700, "middle"))
    b.append(arrow(472, 376, 506, 376, BLUE, 1.8))
    b.append(rect(506, 356, 240, 40, GOLDL, GOLD, 10, 1.2))
    b.append(txt(626, 381, "转对话 · 人处理 · 回主干", 12, GOLD, 700, "middle"))
    b.append(txt(48, 436,
                 "进化方向：从对话到流水线。反过来（一上来画大流程图）是常见死法",
                 13.5, INK, 600))
    return wrap(h, "".join(b), "编排三形态")


def main():
    figs = [
        ("fig-10-1.svg", fig_10_1, "编排时机三看"),
        ("fig-10-2.svg", fig_10_2, "SOP 四步转化法"),
        ("fig-10-3.svg", fig_10_3, "编排三形态"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 10 章配图")


if __name__ == "__main__":
    main()
