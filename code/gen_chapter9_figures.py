# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 9 章配图（纯静态 SVG）。

输出：../assets/fig-9-1.svg ~ fig-9-3.svg
运行：python3 code/gen_chapter9_figures.py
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


def fig_9_1():
    """研发四块阵地。"""
    h = 430
    quads = [
        (48, 110, "① 需求与文档", GOLDL, GOLD, "口头需求 → 结构化文档",
         "旧代码 → 逆向考古", "ROI：文档不再是黑洞"),
        (450, 110, "② 日志与排障", BLUEL, BLUE, "查日志 → 问日志",
         "时间线 + 可疑点排序", "省的是翻五个系统的时间"),
        (48, 260, "③ 测试资产", GREENL, GREEN, "用例生成 · 维护 · 报告",
         "历史 bug → 回归用例", "规则明确的文本工作"),
        (450, 260, "④ 代码知识库", REDL, RED, "ADR · 方案 · 代码导读入库",
         "新人提问即答", "资深经验不再只在 Slack 里"),
    ]
    b = [head("图 9-1 · 研发选活", "代码之外的四块确定性阵地")]
    for x, y, t, bg, fg, l1, l2, note in quads:
        b.append(rect(x, y, 382, 138, CARD, fg, 14, 1.6))
        b.append(rect(x, y, 382, 36, bg, None, 14))
        b.append(rect(x, y, 220, 36, bg, None, 0))
        b.append(txt(x + 16, y + 25, t, 14.5, fg, 700))
        b.append(txt(x + 16, y + 62, "· " + l1, 13, INK, 500))
        b.append(txt(x + 16, y + 88, "· " + l2, 13, INK, 500))
        b.append(txt(x + 16, y + 118, note, 11.5, SUB, 500))
    b.append(txt(48, 416,
                 "AI 写代码本身：只适合边界清晰的小函数 / 样板 / 单测——合入主干前的人审一环不能省",
                 13, SUB, 500))
    return wrap(h, "".join(b), "研发四块阵地")


def fig_9_2():
    """合同初审流水线五步。"""
    h = 460
    steps = [
        ("① 要素提取", "主体 · 金额 · 期限 · 违约 · 管辖"),
        ("② 条款比对", "与标准模板逐条对比，标注偏离项"),
        ("③ 风险检索", "合规清单 + 历史纠纷案例比对"),
        ("④ 一致性检查", "大小写 · 日期 · 称谓（人眼必漏项）"),
        ("⑤ 初审报告", "一页纸问题清单：位置 + 理由"),
    ]
    b = [head("图 9-2 · 法务流水线", "合同初审五步：快十倍，但不担责任")]
    for i, (t, d) in enumerate(steps):
        y = 110 + i * 62
        hot = i == 4
        b.append(rect(48, y, 560, 50, GOLDL if hot else CARD,
                      GOLD if hot else LINE, 12, 1.8 if hot else 1.4))
        b.append(txt(66, y + 31, t, 14.5, GOLD if hot else INK, 700))
        b.append(txt(240, y + 31, d, 13, INK, 500))
        if i < 4:
            b.append(arrow(88, y + 50, 88, y + 62, GOLD, 2))
    b.append(arrow(608, 400, 660, 400, GOLD, 2))
    b.append(rect(660, 356, 172, 88, GREENL, GREEN, 12, 1.6))
    b.append(txt(746, 384, "律师接手", 14.5, GREEN, 700, "middle"))
    b.append(txt(746, 408, "从「通读」到「逐条核」", 11.5, INK, 500, "middle"))
    b.append(txt(746, 430, "署名永远是人", 11.5, SUB, 500, "middle"))
    b.append(rect(48, 424, 560, 30, GOLDL, None, 8))
    b.append(txt(66, 444, "分工线写死：AI 到「校验」，专业判断从问题清单开始",
                 12.5, INK, 600))
    return wrap(h, "".join(b), "合同初审流水线")


def fig_9_3():
    """三心法。"""
    h = 380
    b = [head("图 9-3 · 通用心法", "高专业度场景三心法")]
    cards = [
        (48, "攻周边，不攻内核", "内核是专业判断，周边是搬运整理",
         "时间花在判断上", GOLDL, GOLD),
        (315, "AI 立靶，人开枪", "产出 = 问题清单 + 坐标 + 理由",
         "不带结论，那是人的事", BLUEL, BLUE),
        (582, "经验沉淀成知识库", "隐性知识入库，AI 才开始「懂你们」",
         "模板资产的进阶版", GREENL, GREEN),
    ]
    for x, t, d1, d2, bg, fg in cards:
        b.append(rect(x, 110, 250, 170, CARD, fg, 14, 1.6))
        b.append(circle(x + 125, 150, 22, bg))
        b.append(txt(x + 125, 157, t[0], 14, fg, 700, "middle"))
        b.append(txt(x + 125, 196, t, 15.5, INK, 700, "middle"))
        b.append(txt(x + 125, 224, d1, 11.5, SUB, 500, "middle"))
        b.append(txt(x + 125, 254, d2, 11.5, INK, 600, "middle"))
    b.append(rect(48, 304, W - 96, 56, GOLDL, None, 10))
    b.append(txt(66, 328, "适用所有专业知识密集部门：研发 · 法务 · 医疗 · 财务分析 · 投研",
                 13.5, INK, 600))
    b.append(txt(66, 350, "共通点：判断的注意力密度，是这些部门提效的本质", 12, SUB, 500))
    return wrap(h, "".join(b), "高专业度三心法")


def main():
    figs = [
        ("fig-9-1.svg", fig_9_1, "研发四块阵地"),
        ("fig-9-2.svg", fig_9_2, "合同初审流水线"),
        ("fig-9-3.svg", fig_9_3, "高专业度三心法"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 9 章配图")


if __name__ == "__main__":
    main()
