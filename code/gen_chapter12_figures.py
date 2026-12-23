# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 12 章配图（纯静态 SVG）。

输出：../assets/fig-12-1.svg ~ fig-12-3.svg
运行：python3 code/gen_chapter12_figures.py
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


def fig_12_1():
    """三种死法。"""
    h = 400
    cols = [
        ("运动式", "高层发文件定 KPI", ["为指标硬上任务",
         "季度汇报漂亮", "季度一过集体回潮"], "药方：习惯化", REDL, RED),
        ("断崖式", "试点好→全司推广", ["骨干分身乏术",
         "部门条件差异大", "推广变救火大会"], "药方：复制机制", BLUEL, BLUE),
        ("挤压式", "指标层层加码", ["省时被填更多活",
         "一线表演使用", "截图涨产出不涨"], "药方：收益分享", GOLDL, GOLD),
    ]
    b = [head("图 12-1 · 病根诊断", "「用不起来」的三种死法")]
    for i, (t, d, rows, cure, bg, fg) in enumerate(cols):
        x = 48 + i * 266
        b.append(rect(x, 110, 250, 216, bg, fg, 14, 1.8))
        b.append(txt(x + 20, 140, "死法 · " + t, 15, fg, 700))
        b.append(txt(x + 20, 164, d, 12, SUB, 500))
        b.append(line(x + 20, 176, x + 230, 176, fg, 1))
        for j, r in enumerate(rows):
            b.append(txt(x + 20, 204 + j * 30, "· " + r, 12.5, INK, 500))
        b.append(rect(x + 20, 288, 210, 26, fg, None, 8))
        b.append(txt(x + 125, 306, cure, 12, WHITE, 700, "middle"))
    b.append(rect(48, 344, W - 96, 42, GOLDL, None, 10))
    b.append(txt(66, 372, "变革动的是每个人的工作习惯和安全感——七成失败不在上线，在上线后三个月",
                 14, INK, 600))
    return wrap(h, "".join(b), "三种死法")


def fig_12_2():
    """推广三步。"""
    h = 430
    b = [head("图 12-2 · 推广路线", "星火 → 连片 → 燎原：每步一道门")]
    steps = [
        (48, "① 星火", "1 个试点部门", "90 天路线图 + 第一批战果",
         "门：出现自发的第二用户", GOLDL, GOLD),
        (315, "② 连片", "3–5 个相邻部门", "种子 + 说明书 + 连接成套复制",
         "门：两个部门长出自己的种子", BLUEL, BLUE),
        (582, "③ 燎原", "全公司 + 制度化", "准入门槛 · 安全门槛 · 季度减肥",
         "门：制度无人督导照常运转", GREENL, GREEN),
    ]
    for x, t, scope, action, gate, bg, fg in steps:
        b.append(rect(x, 110, 250, 240, CARD, fg, 14, 1.6))
        b.append(rect(x, 110, 250, 36, bg, None, 14))
        b.append(rect(x, 110, 170, 36, bg, None, 0))
        b.append(txt(x + 16, 135, t, 15, fg, 700))
        b.append(txt(x + 234, 135, scope, 11, SUB, 600, "end"))
        b.append(txt(x + 18, 178, "动作", 11.5, SUB, 600))
        b.append(txt(x + 18, 202, action, 12.5, INK, 600))
        b.append(line(x + 18, 218, x + 232, 218, LINE, 1))
        b.append(txt(x + 18, 246, "门条件", 11.5, SUB, 600))
        b.append(txt(x + 18, 270, gate, 12.5, fg, 700))
        b.append(txt(x + 18, 320, "自发性是复制可行性的", 11, SUB, 500))
        b.append(txt(x + 18, 336, "唯一真证明", 11, SUB, 500))
    b.append(arrow(298, 230, 315, 230, GOLD, 2))
    b.append(arrow(565, 230, 582, 230, GOLD, 2))
    b.append(txt(48, 384,
                 "诚实周期：试点到制度化，中型企业 18–24 个月——承诺 6 个月「全面 AI 化」的计划都在为死法埋单",
                 13.5, INK, 600))
    return wrap(h, "".join(b), "推广三步")


def fig_12_3():
    """ROI 三段账。"""
    h = 400
    b = [head("图 12-3 · 算账的艺术", "ROI 三段：投入看得全、收益数行为、续命看曲线")]
    segs = [
        (48, "成本段 · 算全 TCO", ["订阅与调用（显性）", "建设配置人力", "喂养成本（别漏算）"], REDL, RED),
        (315, "收益段 · 只数行为", ["每周收回小时数", "错误率 · 交付时长", "组织智能三层指标"], GOLDL, GOLD),
        (582, "续命段 · 看曲线", ["任务数自然增长？", "种子用户在增加？", "曲线平了才危险"], BLUEL, BLUE),
    ]
    for x, t, rows, bg, fg in segs:
        b.append(rect(x, 110, 250, 190, CARD, fg, 14, 1.6))
        b.append(rect(x, 110, 250, 36, bg, None, 14))
        b.append(rect(x, 110, 170, 36, bg, None, 0))
        b.append(txt(x + 125, 135, t, 14, fg, 700, "middle"))
        for j, r in enumerate(rows):
            b.append(txt(x + 20, 186 + j * 34, "· " + r, 12.5, INK, 500))
    # 增长曲线
    b.append(rect(48, 320, 420, 60, CARD, LINE, 10))
    pts = [(70, 372), (140, 362), (210, 352), (280, 344), (350, 342), (420, 342)]
    for i in range(len(pts) - 1):
        b.append(arrow(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], GREEN, 2))
    b.append(txt(60, 338, "健康曲线：自然生长", 12, GREEN, 600))
    b.append(txt(488, 348, "快照好看但曲线走平的项目", 13, RED, 700))
    b.append(txt(488, 372, "才是真正危险的项目——它已经停止生长了", 12, SUB, 500))
    return wrap(h, "".join(b), "ROI 三段账")


def main():
    figs = [
        ("fig-12-1.svg", fig_12_1, "三种死法"),
        ("fig-12-2.svg", fig_12_2, "推广三步"),
        ("fig-12-3.svg", fig_12_3, "ROI 三段账"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 12 章配图")


if __name__ == "__main__":
    main()
