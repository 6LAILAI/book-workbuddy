# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 8 章配图（纯静态 SVG）。

输出：../assets/fig-8-1.svg ~ fig-8-4.svg
运行：python3 code/gen_chapter8_figures.py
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


def fig_8_1():
    """销售一天时间分配。"""
    h = 400
    b = [head("图 8-1 · 时间账", "销售的一天：把 2.5 小时还给卖东西")]
    b.append(txt(48, 132, "有效时间 6 小时", 14, SUB, 600))
    b.append(rect(48, 140, 784, 56, "#F4F1EB", None, 10))
    b.append(rect(48, 140, 784 * 0.58, 56, GOLD, None, 10))
    b.append(txt(48 + 784 * 0.29, 174, "卖东西 3.5h", 14, WHITE, 700, "middle"))
    b.append(rect(48 + 784 * 0.58, 140, 784 * 0.42, 56, BLUE, None, 10))
    b.append(txt(48 + 784 * 0.58 + 784 * 0.21, 174, "杂活 2.5h", 14, WHITE, 700, "middle"))
    tasks = [("查客户资料", "→ 备战包"), ("写跟进记录", "→ 30 秒录入"),
             ("整理报价单", "→ 初稿自动生成"), ("翻方案文档", "→ 资料库即答")]
    for j, (t, s) in enumerate(tasks):
        col, row = j % 2, j // 2
        x = 48 + col * 400
        y = 220 + row * 56
        b.append(rect(x, y, 384, 46, CARD, LINE, 10))
        b.append(txt(x + 16, y + 29, t, 13.5, SUB, 600))
        b.append(txt(x + 190, y + 29, s, 13.5, GOLD, 700))
    b.append(rect(48, 348, W - 96, 40, GOLDL, None, 10))
    b.append(txt(66, 374, "Agent 吃掉杂活，销售拿回 2.5 小时——直接换成有效拜访时长",
                 14.5, INK, 600))
    return wrap(h, "".join(b), "销售时间账")


def fig_8_2():
    """客服三层路由。"""
    h = 420
    b = [head("图 8-2 · 客服架构", "三层路由：标准问自动、复杂问辅助、情绪必转人")]
    layers = [
        (48, 110, "① 自主应答", GREENL, GREEN, "高频标准问题",
         "知识库直接答 · 带出处", "目标消化 60–70%"),
        (48, 210, "② 辅助应答", GOLDL, GOLD, "非标准问题",
         "给坐席「建议回复 + 依据」", "新人上手速度翻倍"),
        (48, 310, "③ 人工专属", REDL, RED, "投诉 · 情绪 · 赔付",
         "识别并立刻转人 + 对话摘要", "宁多转，不硬聊"),
    ]
    for x, y, t, bg, fg, scope, how, goal in layers:
        b.append(rect(x, y, 660, 86, CARD, fg, 14, 1.6))
        b.append(rect(x, y, 170, 86, bg, None, 14))
        b.append(rect(x, y, 100, 86, bg, None, 0))
        b.append(txt(x + 85, y + 51, t, 15, fg, 700, "middle"))
        b.append(txt(240, y + 32, scope, 14, INK, 700))
        b.append(txt(240, y + 58, how, 12.5, SUB, 500))
        b.append(txt(720, y + 44, goal, 12, fg, 600))
        b.append(txt(720, y + 64, "", 10, SUB))
    b.append(txt(48, 408,
                 "安全指标：转人工及时率——掉了立刻收紧第一层权限",
                 14, RED, 600))
    return wrap(h, "".join(b), "客服三层路由")


def fig_8_3():
    """内容生产流水线。"""
    h = 400
    b = [head("图 8-3 · 内容流水线", "人做母版，AI 做长尾，数据反哺创意")]
    steps = [
        (48, "母版", "人定创意", "深度长文 / campaign / 主视觉", GOLDL, GOLD),
        (315, "变体", "AI 量产", "公众号 / 小红书 / 短视频 / 邮件", BLUEL, BLUE),
        (582, "回收", "数据汇总", "周报 + 最优最差变体标注", GREENL, GREEN),
    ]
    for x, t, sub, d, bg, fg in steps:
        b.append(rect(x, 110, 250, 130, CARD, fg, 14, 1.6))
        b.append(circle(x + 125, 152, 24, bg))
        b.append(txt(x + 125, 159, t[0], 15, fg, 700, "middle"))
        b.append(txt(x + 125, 200, t + " · " + sub, 16, INK, 700, "middle"))
        b.append(txt(x + 125, 226, d, 11.5, SUB, 500, "middle"))
    b.append(arrow(298, 175, 315, 175, GOLD, 2))
    b.append(arrow(565, 175, 582, 175, GOLD, 2))
    # 反哺回路
    b.append(line(707, 240, 707, 286, GREEN, 1.8, "5 5"))
    b.append(line(707, 286, 173, 286, GREEN, 1.8, "5 5"))
    b.append(arrow(173, 286, 173, 246, GREEN, 1.8, "5 5"))
    b.append(txt(440, 280, "数据反哺下一批母版创意", 12.5, GREEN, 700, "middle"))
    b.append(rect(48, 316, W - 96, 56, GOLDL, None, 10))
    b.append(txt(66, 340, "产能算法：同样 5 人，campaign 变体 8 → 40 个/月", 14, INK, 600))
    b.append(txt(66, 362, "省的不是人力，是试错密度——变体试多了，爆款概率自然上去",
                 12.5, SUB, 500))
    return wrap(h, "".join(b), "内容生产流水线")


def fig_8_4():
    """ROI 虚账真账对照。"""
    h = 400
    b = [head("图 8-4 · 防虚算法", "ROI：别拿 AI 产出量凑数，数业务行为改变")]
    b.append(txt(240, 136, "虚账（别报）", 14, RED, 700, "middle"))
    b.append(txt(640, 136, "真账（要报）", 14, GREEN, 700, "middle"))
    rows = [
        ("AI 生成内容篇数", "变体试错密度 × 爆款率变化"),
        ("自主应答条数", "自主解决率 × 单条处理成本差"),
        ("跟进记录条数", "CRM 完整率 → 销售预测准确率"),
        ("「节省人力」估值", "销售有效拜访时长（周净增小时）"),
    ]
    for j, (xu, zhen) in enumerate(rows):
        y = 152 + j * 56
        b.append(rect(48, y, 384, 46, REDL, RED, 10, 1.2))
        b.append(txt(240, y + 29, xu, 13, RED, 600, "middle"))
        b.append(arrow(446, y + 23, 474, y + 23, GOLD, 2))
        b.append(rect(474, y, 358, 46, GREENL, GREEN, 10, 1.2))
        b.append(txt(653, y + 29, zhen, 12.5, GREEN, 600, "middle"))
    b.append(txt(48, 386,
                 "虚账数 AI 的产出量，真账数业务的行为改变——第 12 章把这套原则推广到全公司",
                 13.5, SUB, 500))
    return wrap(h, "".join(b), "ROI 虚账真账对照")


def main():
    figs = [
        ("fig-8-1.svg", fig_8_1, "销售时间账"),
        ("fig-8-2.svg", fig_8_2, "客服三层路由"),
        ("fig-8-3.svg", fig_8_3, "内容生产流水线"),
        ("fig-8-4.svg", fig_8_4, "ROI 虚账真账对照"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 8 章配图")


if __name__ == "__main__":
    main()
