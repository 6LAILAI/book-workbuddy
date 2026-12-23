# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 7 章配图（纯静态 SVG）。

输出：../assets/fig-7-1.svg ~ fig-7-3.svg
运行：python3 code/gen_chapter7_figures.py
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


def fig_7_1():
    """财务任务地图。"""
    h = 440
    rows = [
        ("单据审核", "规则明确 · 量大", "按规则初审 + 疑点标注", "AI 到校验，会计过审", GOLDL, GOLD),
        ("三单对账", "跨系统 · 比对型", "自动匹配 + 差异清单", "AI 到校验，差异留给人", BLUEL, BLUE),
        ("报表编制", "口径多 · 月初集中", "数据拉取 + 初稿编制", "AI 出初稿，人定稿", GREENL, GREEN),
        ("付款执行", "不可逆 · 高危", "只做准备工作", "执行前必须人确认", REDL, RED),
    ]
    b = [head("图 7-1 · 财务选活", "三高一稳：分工线普遍比别的部门更靠前")]
    for i, (t, f1, f2, f3, bg, fg) in enumerate(rows):
        y = 110 + i * 74
        b.append(rect(48, y, 160, 62, bg, fg, 10, 1.6))
        b.append(txt(128, y + 38, t, 15.5, fg, 700, "middle"))
        b.append(rect(220, y, 190, 62, CARD, LINE, 10))
        b.append(txt(232, y + 37, f1, 13, INK, 500))
        b.append(rect(422, y, 240, 62, CARD, LINE, 10))
        b.append(txt(434, y + 37, f2, 13, INK, 600))
        b.append(rect(674, y, 158, 62, CARD, LINE, 10))
        b.append(txt(686, y + 37, f3, 12, SUB, 600))
    b.append(rect(48, 400, W - 96, 34, REDL, None, 8))
    b.append(txt(440, 418, "财务错误代价是钱和合规：不可逆动作一概不放权",
                 14, RED, 700, "middle"))
    return wrap(h, "".join(b), "财务任务地图")


def fig_7_2():
    """审单三层。"""
    h = 430
    b = [head("图 7-2 · 审单模式", "AI 划重点，人做裁决：审单三层")]
    layers = [
        ("规则层", "硬性规则", "抬头 · 税号 · 金额 · 日期", "不合格直接退回", GOLDL, GOLD),
        ("匹配层", "语义比对", "发票 ↔ 事由 ↔ 行程 ↔ 合同", "不一致标黄（AI 强项）", BLUEL, BLUE),
        ("异常层", "统计疑点", "同月多次 · 金额临界 · 连号", "标注出来供人留意", REDL, RED),
    ]
    for i, (t, k, d1, d2, bg, fg) in enumerate(layers):
        y = 110 + i * 88
        b.append(rect(48, y, 560, 74, CARD, fg, 14, 1.6))
        b.append(circle(96, y + 37, 24, bg))
        b.append(txt(96, y + 44, str(i + 1), 15, fg, 700, "middle"))
        b.append(txt(140, y + 30, t + " · " + k, 16, INK, 700))
        b.append(txt(140, y + 58, d1 + " ｜ " + d2, 12.5, SUB, 500))
    b.append(rect(636, 110, 196, 174, GREENL, GREEN, 12, 1.6))
    b.append(txt(734, 140, "输出：疑点清单", 14, GREEN, 700, "middle"))
    for j, (c, lab, n) in enumerate([("绿", "全过直接过", "70–80%"),
                                      ("黄", "存疑 + 原因", "交会计"),
                                      ("红", "硬性不符", "退回")]):
        y = 168 + j * 40
        b.append(circle(672, y + 10, 13, GREEN if j == 0 else (GOLD if j == 1 else RED)))
        b.append(txt(672, y + 15, c, 12, WHITE, 700, "middle"))
        b.append(txt(694, y + 9, lab, 12, INK, 600))
        b.append(txt(694, y + 24, n, 10.5, SUB, 500))
    b.append(rect(48, 386, W - 96, 36, GOLDL, None, 10))
    b.append(txt(66, 410, "会计工作量降到 1/3，注意力全部用在真正需要判断的地方",
                 14, INK, 600))
    return wrap(h, "".join(b), "审单三层")


def fig_7_3():
    """业财协同前后对比。"""
    h = 380
    b = [head("图 7-3 · 协同升级", "从「月底要数等数」到「随时问数即答」")]
    b.append(rect(48, 110, 380, 150, REDL, RED, 14, 1.6))
    b.append(txt(238, 140, "传统模式", 15, RED, 700, "middle"))
    b.append(txt(238, 170, "业务：「华东区本月毛利多少？」", 12.5, INK, 500, "middle"))
    b.append(txt(238, 198, "→ 等财务月底出报表", 12.5, INK, 500, "middle"))
    b.append(txt(238, 232, "周期：周级 · 口径还常常对不上", 12, SUB, 500, "middle"))
    b.append(arrow(438, 185, 452, 185, GOLD, 3))
    b.append(rect(452, 110, 380, 150, GREENL, GREEN, 14, 1.6))
    b.append(txt(642, 140, "Agent 模式", 15, GREEN, 700, "middle"))
    b.append(txt(642, 170, "业务用自然语言直接问", 12.5, INK, 500, "middle"))
    b.append(txt(642, 198, "→ 按口径字典即答 + 计算过程", 12.5, INK, 500, "middle"))
    b.append(txt(642, 232, "周期：分钟级 · 口径业务财务一套", 12, SUB, 500, "middle"))
    b.append(rect(48, 284, W - 96, 70, GOLDL, None, 10))
    b.append(txt(66, 310, "落地三件事：① 口径对齐（口径字典）② 数据通道（权限到粒度）③ 问答任务（附计算过程）",
                 13.5, INK, 600))
    b.append(txt(66, 338, "边界：协同的是分析口径，不是一切数据——L3/L4 通道照旧管控",
                 12.5, SUB, 500))
    return wrap(h, "".join(b), "业财协同前后对比")


def main():
    figs = [
        ("fig-7-1.svg", fig_7_1, "财务任务地图"),
        ("fig-7-2.svg", fig_7_2, "审单三层"),
        ("fig-7-3.svg", fig_7_3, "业财协同前后对比"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 7 章配图")


if __name__ == "__main__":
    main()
