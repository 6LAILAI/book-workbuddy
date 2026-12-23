# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 6 章配图（纯静态 SVG）。

输出：../assets/fig-6-1.svg ~ fig-6-3.svg
运行：python3 code/gen_chapter6_figures.py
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


def fig_6_1():
    """HR 任务三级分级。"""
    h = 430
    b = [head("图 6-1 · 分级地图", "HR 任务三级：能交什么，绝不能交什么")]
    rows = [
        ("绿 · 提效区", GREENL, GREEN, "简历初筛 · 入职流程 · 政策问答 · 培训资料整理",
         "Agent 直接干，人抽查"),
        ("黄 · 辅助区", GOLDL, GOLD, "面试题生成 · 评估参考 · 留任信号 · 陪练",
         "AI 出参考，人做决策"),
        ("红 · 禁区", REDL, RED, "录用 · 绩效评级 · 调薪 · 解除劳动关系 · 处分",
         "只提供数据，绝不参与决定"),
    ]
    for i, (t, bg, fg, tasks, role) in enumerate(rows):
        y = 112 + i * 98
        b.append(rect(48, y, 784, 84, CARD, fg, 14, 1.6))
        b.append(rect(48, y, 130, 84, bg, None, 14))
        b.append(rect(48, y, 70, 84, bg, None, 0))
        b.append(txt(113, y + 50, t, 16, fg, 700, "middle"))
        b.append(txt(200, y + 34, tasks, 14.5, INK, 600))
        b.append(txt(200, y + 64, role, 13, SUB, 500))
    b.append(rect(48, 412 - 18, W - 96, 40, REDL, None, 10))
    b.append(txt(440, 416, "红区的逻辑：涉及对人的决定，责任必须落在可问责的人身上",
                 14.5, RED, 700, "middle"))
    return wrap(h, "".join(b), "HR 任务三级分级")


def fig_6_2():
    """入职流水线三关。"""
    h = 400
    b = [head("图 6-2 · 流水线", "入职三关：Agent 保证「不会忘」，人守关卡盖章")]
    gates = [
        (48, "材料关", "入职前 3 天", ["发清单收材料", "逐项核对缺项提醒", "齐了通知 HR"],
         "HR 签收", GOLDL, GOLD),
        (315, "账号关", "入职当天", ["按岗位模板提单", "各系统账号申请", "进度追踪到齐"],
         "IT 确认", BLUEL, BLUE),
        (582, "融入关", "第 1/7/30 天", ["新人包 · 适应回访", "30 天反馈初稿", "给 HRBP 参考"],
         "导师打分", GREENL, GREEN),
    ]
    for x, t, when, steps, gate, bg, fg in gates:
        b.append(rect(x, 108, 250, 214, CARD, fg, 14, 1.6))
        b.append(rect(x, 108, 250, 34, bg, None, 14))
        b.append(rect(x, 108, 150, 34, bg, None, 0))
        b.append(txt(x + 16, 131, t, 15, fg, 700))
        b.append(txt(x + 234, 131, when, 11.5, SUB, 600, "end"))
        for j, s in enumerate(steps):
            b.append(txt(x + 18, 170 + j * 34, "· " + s, 12.5, INK, 500))
        b.append(rect(x + 18, 274, 214, 34, bg, fg, 8, 1.2))
        b.append(txt(x + 125, 296, "人守关卡：" + gate, 12.5, fg, 700, "middle"))
    b.append(arrow(298, 215, 315, 215, GOLD, 2))
    b.append(arrow(565, 215, 582, 215, GOLD, 2))
    b.append(rect(48, 340, W - 96, 42, GOLDL, None, 10))
    b.append(txt(66, 368, "度量：HR 每次入职 40 分钟 → 10 分钟，「忘了一件事」的事故归零",
                 14.5, INK, 600))
    return wrap(h, "".join(b), "入职流水线三关")


def fig_6_3():
    """政策问答三层路由。"""
    h = 380
    b = [head("图 6-3 · 答得快更要答得对", "政策问答三层路由")]
    b.append(rect(48, 112, 250, 150, GREENL, GREEN, 14, 1.6))
    b.append(txt(173, 142, "① 政策内问题", 15, GREEN, 700, "middle"))
    b.append(txt(173, 172, "「年假还剩几天怎么算」", 12.5, INK, 500, "middle"))
    b.append(txt(173, 200, "直接作答", 13.5, INK, 700, "middle"))
    b.append(txt(173, 228, "必须附出处：哪份文件哪一条", 11.5, SUB, 500, "middle"))
    b.append(rect(315, 112, 250, 150, GOLDL, GOLD, 14, 1.6))
    b.append(txt(440, 142, "② 政策外问题", 15, GOLD, 700, "middle"))
    b.append(txt(440, 172, "「这个特例能不能批」", 12.5, INK, 500, "middle"))
    b.append(txt(440, 200, "明确转人工", 13.5, INK, 700, "middle"))
    b.append(txt(440, 228, "给出专员联系方式，不硬答", 11.5, SUB, 500, "middle"))
    b.append(rect(582, 112, 250, 150, REDL, RED, 14, 1.6))
    b.append(txt(707, 142, "③ 个人数据", 15, RED, 700, "middle"))
    b.append(txt(707, 172, "「我的工资条呢」", 12.5, INK, 500, "middle"))
    b.append(txt(707, 200, "不碰", 13.5, INK, 700, "middle"))
    b.append(txt(707, 228, "个人敏感数据不进问答", 11.5, SUB, 500, "middle"))
    b.append(rect(48, 290, W - 96, 56, GOLDL, None, 10))
    b.append(txt(66, 314, "「带依据说话」是底线：答案必须能指出政策原文", 14, INK, 600))
    b.append(txt(66, 336, "「不知道就说不知道，比答错好一万倍」", 13, SUB, 500))
    return wrap(h, "".join(b), "政策问答三层路由")


def main():
    figs = [
        ("fig-6-1.svg", fig_6_1, "HR 任务三级分级"),
        ("fig-6-2.svg", fig_6_2, "入职流水线三关"),
        ("fig-6-3.svg", fig_6_3, "政策问答三层路由"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 6 章配图")


if __name__ == "__main__":
    main()
