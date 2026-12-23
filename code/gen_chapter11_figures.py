# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 11 章配图（纯静态 SVG）。

输出：../assets/fig-11-1.svg ~ fig-11-3.svg
运行：python3 code/gen_chapter11_figures.py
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


def fig_11_1():
    """三种协作结构。"""
    h = 460
    b = [head("图 11-1 · 协作结构", "三种基本结构：按复杂度升序选择")]
    # 流水线制
    b.append(txt(48, 138, "① 流水线制（接力）", 14, GREEN, 700))
    b.append(txt(280, 138, "先用它 · 阶段性明确的工作", 12, SUB, 500))
    for i, n in enumerate(["A 采集", "B 分析", "C 成稿", "D 分发"]):
        x = 48 + i * 120
        b.append(rect(x, 150, 100, 40, GREENL, GREEN, 10, 1.2))
        b.append(txt(x + 50, 175, n, 12, GREEN, 700, "middle"))
        if i < 3:
            b.append(arrow(x + 100, 170, x + 120, 170, GREEN, 1.8))
    # 专家组制
    b.append(txt(48, 252, "② 专家组制（会诊）", 14, GOLD, 700))
    b.append(txt(280, 252, "关键判断 · 多视角互补", 12, SUB, 500))
    for i, n in enumerate(["财务视角", "法务视角", "客户视角"]):
        x = 48 + i * 140
        b.append(rect(x, 264, 120, 40, GOLDL, GOLD, 10, 1.2))
        b.append(txt(x + 60, 289, n, 12, GOLD, 700, "middle"))
        b.append(arrow(x + 60, 304, x + 60, 336, GOLD, 1.6))
    b.append(rect(48, 336, 400, 36, CARD, LINE, 10))
    b.append(txt(248, 359, "汇总者（人或主智能体）整合", 12, INK, 600, "middle"))
    # 团队制
    b.append(txt(560, 252, "③ 团队制（项目组）", 14, BLUE, 700))
    b.append(txt(560, 272, "复杂项目 · 最强也最贵", 11, SUB, 500))
    b.append(rect(560, 288, 272, 44, BLUEL, BLUE, 10, 1.4))
    b.append(txt(696, 315, "主智能体 · 项目经理", 12.5, BLUE, 700, "middle"))
    b.append(arrow(620, 332, 620, 352, BLUE, 1.6))
    b.append(arrow(696, 332, 696, 352, BLUE, 1.6))
    b.append(arrow(772, 332, 772, 352, BLUE, 1.6))
    for i, n in enumerate(["成员 A", "成员 B", "成员 C"]):
        x = 560 + i * 92
        b.append(rect(x, 352, 80, 36, CARD, BLUE, 8, 1.2))
        b.append(txt(x + 40, 375, n, 11.5, BLUE, 700, "middle"))
    b.append(rect(48, 410, W - 96, 40, GOLDL, None, 10))
    b.append(txt(66, 436,
                 "选择顺序：能单就单 → 能流水线就流水线 → 专家组用于关键判断 → 团队制留给复杂项目",
                 13.5, INK, 600))
    return wrap(h, "".join(b), "三种协作结构")


def fig_11_2():
    """经营分析项目组。"""
    h = 420
    b = [head("图 11-2 · 团队制实例", "经营分析项目组：主编排 + 四成员 + 一道人关卡")]
    b.append(rect(300, 108, 280, 56, BLUEL, BLUE, 12, 1.6))
    b.append(txt(440, 132, "主编排智能体", 15, BLUE, 700, "middle"))
    b.append(txt(440, 152, "只编排，不做专业内容", 11.5, SUB, 500, "middle"))
    members = [
        (48, "财务成员", "口径字典 + 报表"),
        (252, "销售成员", "预测 + 备战资产"),
        (456, "市场成员", "campaign 复盘"),
        (660, "HR 成员", "人效分析"),
    ]
    for x, n, d in members:
        b.append(arrow(440, 164, x + 90, 210, GOLD, 1.6, "4 3"))
        b.append(rect(x, 210, 180, 66, CARD, GOLD, 12, 1.4))
        b.append(txt(x + 90, 238, n, 13.5, GOLD, 700, "middle"))
        b.append(txt(x + 90, 262, d, 11, SUB, 500, "middle"))
        b.append(arrow(x + 90, 276, 440, 322, GOLD, 1.6, "4 3"))
    b.append(rect(300, 322, 280, 52, GOLDL, GOLD, 12, 1.6))
    b.append(txt(440, 344, "汇总裁决 · 人工关卡", 14, GOLD, 700, "middle"))
    b.append(txt(440, 366, "财务总监 + 经营会召集人终审", 11.5, INK, 500, "middle"))
    b.append(txt(48, 404,
                 "成员不是新造的——是第 5–9 章部门技能资产挂上协作接口；交接用统一模板（口径/来源/存疑）",
                 12.5, SUB, 500))
    return wrap(h, "".join(b), "经营分析项目组")


def fig_11_3():
    """三道闸门 + 组织智能三层。"""
    h = 470
    b = [head("图 11-3 · 冷静的闸门", "先过三问，再上多智能体")]
    gates = [
        ("闸门一", "单智能体真的不够吗？", "80% 需求：单智能体 + 流程编排", REDL, RED),
        ("闸门二", "多视角值 N 倍成本吗？", "周报不值，董事会战略决策值", GOLDL, GOLD),
        ("闸门三", "出错时能定位吗？", "没有校验的协作 = 错误放大 N 倍", BLUEL, BLUE),
    ]
    for i, (k, q, d, bg, fg) in enumerate(gates):
        x = 48 + i * 266
        b.append(rect(x, 110, 250, 130, CARD, fg, 14, 1.6))
        b.append(txt(x + 20, 140, k, 13, fg, 700))
        b.append(txt(x + 20, 170, q, 14.5, INK, 700))
        b.append(txt(x + 20, 200, d, 12, SUB, 500))
        b.append(txt(x + 200, 222, "✕ 不过则回第 10 章", 10.5, RED, 600))
    # 组织智能三层
    b.append(txt(48, 290, "组织智能三层（协作网络的沉淀物）", 15, INK, 700))
    layers = [
        ("智能资产层", "模板库 · 口径字典 · 话术库", "度量：覆盖率 · 复用率", GREENL, GREEN),
        ("协作结构层", "流程 · 技能 · 交接协议 · 分工线", "度量：端到端流程数 · 关卡通过率", GOLDL, GOLD),
        ("组织记忆层", "历史决策与结果可检索参照", "度量：新决策参照历史的比例", BLUEL, BLUE),
    ]
    for i, (t, d, m, bg, fg) in enumerate(layers):
        y = 304 + i * 52
        b.append(rect(48, y, 200, 44, bg, fg, 10, 1.4))
        b.append(txt(148, y + 28, t, 13.5, fg, 700, "middle"))
        b.append(rect(260, y, 330, 44, CARD, LINE, 10))
        b.append(txt(274, y + 28, d, 12.5, INK, 500))
        b.append(rect(600, y, 232, 44, CARD, LINE, 10))
        b.append(txt(614, y + 28, m, 12, SUB, 500))
    b.append(txt(48, 466 - 10,
                 "知识可检索、流程可复用、经验可参照——这就是「组织智能」的操作性定义",
                 13.5, INK, 600))
    return wrap(h, "".join(b), "三道闸门与组织智能")


def main():
    figs = [
        ("fig-11-1.svg", fig_11_1, "三种协作结构"),
        ("fig-11-2.svg", fig_11_2, "经营分析项目组"),
        ("fig-11-3.svg", fig_11_3, "三道闸门与组织智能"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 11 章配图")


if __name__ == "__main__":
    main()
