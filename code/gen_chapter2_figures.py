# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 2 章配图（纯静态 SVG）。

输出：../assets/fig-2-1.svg ~ fig-2-6.svg
运行：python3 code/gen_chapter2_figures.py
视觉规范与 helper 全部复用 gen_chapter_figures.py，保证全书风格统一。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_chapter_figures import (  # noqa: E402
    W, BG, CARD, LINE, INK, SUB, GOLD, GOLDL, BLUE, BLUEL, RED, REDL,
    GREEN, GREENL, WHITE, e, rect, txt, line, arrow, circle, head, wrap,
    OUT,
)

import xml.etree.ElementTree as ET  # noqa: E402


def fig_2_1():
    """三个典型错位卡片。"""
    h = 420
    cols = [
        ("错位一", "当聊天机器人", "一个会聊天的框",
         ["对话一问一答", "生成完自己搬走", "执行成本没省下"], REDL, RED),
        ("错位二", "当搜索引擎", "一个有答案的库",
         ["什么都问 AI", "AI 给什么信什么", "幻觉进了汇报"], BLUEL, BLUE),
        ("错位三", "当一句话外包", "无所不知的专家",
         ["一句咒语等成品", "不知道公司的事", "产出貌似光鲜"], REDL, RED),
    ]
    b = [head("图 2-1 · 认知错位", "三个典型错位：同一个工具，用成三个旧物种")]
    for i, (kick, title, sub, rows, bg, fg) in enumerate(cols):
        x = 48 + i * 266
        b.append(rect(x, 110, 250, 220, bg, fg, 14, 1.8))
        b.append(txt(x + 20, 140, kick, 13, fg, 700))
        b.append(txt(x + 20, 168, title, 19, INK, 700))
        b.append(txt(x + 20, 192, sub, 13, SUB))
        b.append(line(x + 20, 204, x + 230, 204, fg, 1))
        for j, r in enumerate(rows):
            b.append(txt(x + 20, 232 + j * 30, "· " + r, 14, INK, 500))
    b.append(rect(48, 352, W - 96, 44, GOLDL, None, 10))
    b.append(txt(66, 380,
                 "共同根源：旧地图导航新大陆——把「数字同事」装进了「问答框」的旧笼子",
                 15, INK, 600))
    return wrap(h, "".join(b), "三个典型错位")


def fig_2_2():
    """Agent 三层结构：大脑 / 手 / 眼睛。"""
    h = 470
    rows = [
        ("脑", "大脑 · 推理与规划", "听懂目标，拆解步骤，决定每步用什么工具",
         ["大语言模型", "任务拆解", "策略选择"], GOLDL, GOLD),
        ("手", "手 · 工具调用", "不止动嘴，还动手：读文件、写文档、调系统",
         ["连接器", "MCP", "浏览器"], BLUEL, BLUE),
        ("眼", "眼睛 · 反馈校验", "干完看结果：写进去了吗？对齐了吗？错了回头改",
         ["执行反馈", "结果校验", "异常上抛"], GREENL, GREEN),
    ]
    b = [head("图 2-2 · 本质结构", "Agent 的三层：大脑想、手去做、眼睛看结果")]
    for i, (icon, title, desc, chips, bg, fg) in enumerate(rows):
        y = 112 + i * 108
        b.append(rect(48, y, 560, 94, CARD, LINE, 14))
        b.append(circle(100, y + 47, 26, bg))
        b.append(txt(100, y + 55, icon, 20, fg, 700, "middle"))
        b.append(txt(146, y + 38, title, 18, INK, 700))
        b.append(txt(146, y + 68, desc, 13, SUB))
        cx = 640
        b.append(txt(cx, y + 34, "对应能力", 12, SUB, 700))
        # 横排小标签
        for j, c in enumerate(chips[:3]):
            b.append(rect(cx + j * 76, y + 42, 70, 24, bg, fg, 8, 1.2))
            b.append(txt(cx + j * 76 + 35, y + 58, c, 12, fg, 700, "middle"))
        if len(chips) > 3:
            b.append(rect(cx + 3 * 76, y + 42, 70, 24, bg, fg, 8, 1.2))
            b.append(txt(cx + 3 * 76 + 35, y + 58, chips[3], 12, fg, 700, "middle"))
    b.append(rect(48, 440 - 8, W - 96, 40, GOLDL, None, 10))
    b.append(txt(66, 460,
                 "聊天机器人只有「嘴」；Agent 的标志是三层俱全：会把活干完、会回头看错",
                 15, INK, 600))
    return wrap(h, "".join(b), "Agent 三层结构")


def fig_2_3():
    """能力光谱：五档。"""
    h = 400
    items = [
        ("① 检索", "搜索引擎", "到「找到」", False),
        ("② 生成", "聊天机器人", "到「说出」", False),
        ("③ 辅助", "Copilot", "到「帮手」", False),
        ("④ 编排", "工作流 / RPA", "到「做完」", False),
        ("⑤ 智能体", "Agent", "做完且应变", True),
    ]
    bw, gap = 148, 11
    b = [head("图 2-3 · 一把尺子", "能力光谱：从「给你信息」到「替你做完」")]
    for i, (name, rep, upto, hot) in enumerate(items):
        x = 48 + i * (bw + gap)
        b.append(rect(x, 120, bw, 118, GOLDL if hot else CARD,
                      GOLD if hot else LINE, 12, 1.8 if hot else 1.4))
        b.append(txt(x + bw / 2, 150, name, 16, GOLD if hot else INK, 700, "middle"))
        b.append(txt(x + bw / 2, 176, rep, 13, SUB, 500, "middle"))
        b.append(line(x + 14, 190, x + bw - 14, 190, LINE, 1))
        b.append(txt(x + bw / 2, 216, upto, 14, INK, 700, "middle"))
        if i < 4:
            b.append(arrow(x + bw + 1, 179, x + bw + gap - 1, 179, GOLD, 2))
    # 两个关键跳跃
    b.append(rect(48, 268, 330, 56, BLUEL, BLUE, 10, 1.2))
    b.append(txt(213, 291, "跳跃 1  ② → ③", 13, BLUE, 700, "middle"))
    b.append(txt(213, 312, "从「通用」到「贴身」：开始知道你的材料", 13, INK, 500, "middle"))
    b.append(rect(502, 268, 330, 56, GOLDL, GOLD, 10, 1.2))
    b.append(txt(667, 291, "跳跃 2  ④ → ⑤", 13, GOLD, 700, "middle"))
    b.append(txt(667, 312, "从「按图施工」到「随机应变」：例外处理权", 13, INK, 500, "middle"))
    b.append(txt(48, 366,
                 "评估任何「智能体」产品：先问它在光谱第几档、你付钱买的是哪一段",
                 15, SUB, 500))
    return wrap(h, "".join(b), "能力光谱五档")


def fig_2_4():
    """六环节闭环 + 各工具下车点。"""
    h = 430
    steps = ["意图表达", "材料准备", "执行", "校验", "交付", "归档"]
    xs = [56 + i * 130 for i in range(6)]
    nw = 118
    b = [head("图 2-4 · 全流程视角", "六个环节：不同工具分别在哪一站下车")]
    for i, (x, s) in enumerate(zip(xs, steps)):
        b.append(rect(x, 116, nw, 60, CARD, LINE, 12))
        b.append(txt(x + nw / 2, 140, str(i + 1), 12, SUB, 700, "middle"))
        b.append(txt(x + nw / 2, 162, s, 16, INK, 700, "middle"))
        if i < 5:
            b.append(arrow(x + nw + 2, 146, xs[i + 1] - 4, 146, GOLD, 2))
    rows = [
        ("聊天机器人", 1, REDL, RED, "第 1 站下车，五站人肉续命"),
        ("Copilot", 3, BLUEL, BLUE, "陪你到执行，后三站要人盯"),
        ("Agent", 6, GOLDL, GOLD, "目标是走完全程——但不是每站都该它走"),
    ]
    for j, (name, upto, bg, fg, note) in enumerate(rows):
        y = 216 + j * 62
        b.append(rect(48, y, 140, 46, bg, fg, 10, 1.4))
        b.append(txt(118, y + 29, name, 14, fg, 700, "middle"))
        x_end = xs[upto - 1] + nw
        b.append(line(100, y + 23, x_end, y + 23, fg, 2))
        b.append(circle(x_end, y + 23, 5, fg))
        mid = (100 + x_end) / 2
        b.append(txt(mid, y + 42, note, 13, SUB, 500, "middle"))
    b.append(txt(48, 414,
                 "人机分工线：风险越高、越不可逆，线越靠前——起步阶段先让 Agent 走到「校验」为止",
                 14, SUB, 500))
    b.append(txt(48, 414,
                 "人机分工线：风险越高、越不可逆，线越靠前——起步阶段先让 Agent 走到「校验」为止",
                 14, SUB, 500))
    return wrap(h, "".join(b), "六环节与下车点")


def fig_2_5():
    """四问决策树。"""
    h = 540
    b = [head("图 2-5 · 选活工具", "该不该交给 Agent：四问决策树")]
    b.append(rect(300, 112, 280, 48, INK, None, 12))
    b.append(txt(440, 142, "该不该交给 Agent？", 17, WHITE, 700, "middle"))
    qs = [
        ("问 1", "写得进岗位说明书吗？", "输入输出先界定清楚"),
        ("问 2", "输入输出说得清吗？", "说不清就先沉淀 SOP"),
        ("问 3", "出错的代价可承受吗？", "不可逆的事别放权"),
        ("问 4", "这活高频吗？", "一年一次的不值得"),
    ]
    for i, (kick, q, why) in enumerate(qs):
        y = 184 + i * 76
        b.append(rect(240, y, 400, 58, CARD, GOLD, 12, 1.6))
        b.append(txt(260, y + 24, kick, 12, GOLD, 700))
        b.append(txt(260, y + 46, q, 16, INK, 700))
        # 否分支 → 右侧暂缓
        b.append(arrow(640, y + 29, 736, y + 29, RED, 1.8, "4 4"))
        b.append(txt(660, y + 20, "否", 13, RED, 700))
        b.append(txt(748, y + 25, "暂缓", 14, RED, 700))
        b.append(txt(748, y + 44, why, 11, SUB, 500))
        if i < 3:
            b.append(arrow(440, y + 58, 440, y + 76, GOLD, 2))
            b.append(txt(452, y + 72, "是", 13, GREEN, 700))
    b.append(arrow(440, 184 + 3 * 76 + 58, 440, 460, GREEN, 2))
    b.append(txt(452, 452, "全部是", 13, GREEN, 700))
    b.append(rect(240, 460, 400, 52, GREENL, GREEN, 12, 1.8))
    b.append(txt(440, 492, "绿灯 · 进入首批任务排期", 17, GREEN, 700, "middle"))
    return wrap(h, "".join(b), "四问决策树")


def fig_2_6():
    """三种角色的期待校准。"""
    h = 430
    cols = [
        ("管理者", "「买了就该降本增效」", "「养一条要喂养的生产线」",
         "算小时账，别按人头算账", GOLDL, GOLD),
        ("一线员工", "「它是来裁我的？」", "「先当助手，再当同事」",
         "第一周就让他甩掉最烦的杂活", GREENL, GREEN),
        ("IT 与安全", "「又一个要运维的软件」", "「一套要治理的权限体系」",
         "管账号的老本事平移过来", BLUEL, BLUE),
    ]
    b = [head("图 2-6 · 组织对齐", "三种人的期待，要分别校准")]
    for i, (role, wrong, right, action, bg, fg) in enumerate(cols):
        x = 48 + i * 266
        b.append(rect(x, 110, 250, 240, CARD, LINE, 14))
        b.append(rect(x, 110, 250, 44, bg, None, 14))
        b.append(rect(x, 110, 250, 22, bg, None, 0))
        b.append(txt(x + 125, 139, role, 17, fg, 700, "middle"))
        b.append(txt(x + 20, 178, "典型期待", 12, RED, 700))
        b.append(txt(x + 20, 202, wrong, 14, INK, 500))
        b.append(arrow(x + 125, 214, x + 125, 246, fg, 2))
        b.append(txt(x + 20, 268, "校准为", 12, fg, 700))
        b.append(txt(x + 20, 292, right, 14, INK, 700))
        b.append(txt(x + 20, 330, "抓手：" + action, 12, SUB, 500))
    b.append(rect(48, 370, W - 96, 42, GOLDL, None, 10))
    b.append(txt(66, 397,
                 "有效形式只有一种：现场演示（真实小活走完全程）+ 一页边界声明，四十分钟胜过十页纲领",
                 14, INK, 600))
    return wrap(h, "".join(b), "三种角色期待校准")


def main():
    figs = [
        ("fig-2-1.svg", fig_2_1, "三个典型错位"),
        ("fig-2-2.svg", fig_2_2, "Agent 三层结构"),
        ("fig-2-3.svg", fig_2_3, "能力光谱五档"),
        ("fig-2-4.svg", fig_2_4, "六环节与下车点"),
        ("fig-2-5.svg", fig_2_5, "四问决策树"),
        ("fig-2-6.svg", fig_2_6, "三种角色期待校准"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)  # XML 合法性自检
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 2 章配图，输出目录：{OUT}")


if __name__ == "__main__":
    main()
