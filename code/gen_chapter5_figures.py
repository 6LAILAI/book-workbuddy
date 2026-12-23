# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 5 章配图（纯静态 SVG）。

输出：../assets/fig-5-1.svg ~ fig-5-4.svg
运行：python3 code/gen_chapter5_figures.py
视觉规范与 helper 复用 gen_chapter_figures.py。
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


def fig_5_1():
    """行政任务地图四象限。"""
    h = 440
    b = [head("图 5-1 · 选活底图", "行政任务地图：四类活，各自先上什么")]
    quads = [
        (140, 112, "汇总类 · 先上", GOLD, GOLDL, "部门周报 / 台账 / 通报",
         "价值最高：规则多例外多，月省 29 小时"),
        (470, 112, "会议类 · 第二", BLUE, BLUEL, "纪要 / 会前包 / 待办追踪",
         "最被看见：全公司受益的活广告"),
        (140, 250, "文档类 · 第三", GREEN, GREENL, "模板起草 / 格式规范 / 归档检索",
         "依赖模板沉淀，先建资产再上任务"),
        (470, 250, "协调类 · 最后", RED, REDL, "会议室 / 访客 / 差旅 / 资产",
         "单件价值低：答案型先上，操作型后上"),
    ]
    for x, y, t, fg, bg, tasks, note in quads:
        b.append(rect(x, y, 340, 128, CARD, fg, 12, 1.6))
        b.append(rect(x, y, 340, 34, bg, None, 12))
        b.append(rect(x, y, 180, 34, bg, None, 0))
        b.append(txt(x + 16, y + 23, t, 14, fg, 700))
        b.append(txt(x + 16, y + 60, tasks, 13.5, INK, 600))
        b.append(txt(x + 16, y + 92, note, 12, SUB, 500))
    b.append(txt(48, 416, "上线顺序：汇总 → 会议 → 文档 → 协调", 15, INK, 700))
    b.append(txt(270, 416, "（教科书式试点部门：痛感普遍 · 数据轻 · 见效直观）",
                 13, SUB, 500))
    return wrap(h, "".join(b), "行政任务地图")


def fig_5_2():
    """会议三段九步。"""
    h = 460
    b = [head("图 5-2 · 会议闭环", "会议三段九步：每段一个独立智能体任务")]
    segs = [
        (48, "会前 · 材料管家", GOLDL, GOLD,
         ["① 定时收集议题材料", "② 汇总会前包发主持人", "③ 三次未响应升级给人"]),
        (315, "会中 · 纪要速记", BLUEL, BLUE,
         ["④ 录音转文字（ASR）", "⑤ 按「结论/待办/风险」成稿", "⑥ 只记结论不记过程"]),
        (582, "会后 · 待办追踪", GREENL, GREEN,
         ["⑦ 待办拆成任务分发", "⑧ 到期自动提醒", "⑨ 提醒频率要克制"]),
    ]
    for x, title, bg, fg, steps in segs:
        b.append(rect(x, 110, 250, 200, CARD, fg, 14, 1.6))
        b.append(rect(x, 110, 250, 40, bg, None, 14))
        b.append(rect(x, 110, 150, 40, bg, None, 0))
        b.append(txt(x + 125, 137, title, 15, fg, 700, "middle"))
        for j, s in enumerate(steps):
            b.append(txt(x + 20, 180 + j * 38, s, 12.5, INK, 500))
    b.append(arrow(298, 210, 315, 210, GOLD, 2))
    b.append(arrow(565, 210, 582, 210, GOLD, 2))
    b.append(rect(48, 334, W - 96, 44, GOLDL, None, 10))
    b.append(txt(66, 362, "起步姿势：先只上「纪要」一个任务，跑顺两周、建立质量信任，再向两头延伸",
                 14.5, INK, 600))
    b.append(txt(48, 412,
                 "AI 纪要最常犯的错：把讨论过程当结论——模板里写死「只记结论和行动项」",
                 13, SUB, 500))
    return wrap(h, "".join(b), "会议三段九步")


def fig_5_3():
    """任务说明书七要素。"""
    h = 400
    b = [head("图 5-3 · 一页纸", "任务说明书七要素：抄回去就能用")]
    items = [
        ("触发", "每周一 09:30 自动执行"),
        ("输入", "12 个部门周报（文档 + 群附件）"),
        ("规则", "三栏提取 · 环比标注 · 风险独立成段"),
        ("输出", "一页纸周简报，11:00 前发管理层群"),
        ("分工线", "AI 到「校验」，小林复核 10 分钟"),
        ("例外", "未交 / 格式异常 / 口径存疑，各有动作"),
        ("度量", "40 分钟 → 10 分钟；错误率 < 1 处/月"),
    ]
    for i, (k, v) in enumerate(items):
        col, row = i % 2, i // 2
        x = 48 + col * 400
        y = 112 + row * 52
        hot = k in ("例外", "分工线")
        b.append(rect(x, y, 384, 44, GOLDL if hot else CARD,
                      GOLD if hot else LINE, 10, 1.6 if hot else 1.2))
        b.append(txt(x + 16, y + 28, k, 14, GOLD if hot else SUB, 700))
        b.append(txt(x + 108, y + 28, v, 13, INK, 500))
    b.append(rect(48, 348, W - 96, 40, REDL, RED, 10, 1.2))
    b.append(txt(66, 374, "例外规则是说明书里最值钱的部分——它写的是「老员工脑子里的经验」",
                 14.5, RED, 700))
    return wrap(h, "".join(b), "任务说明书七要素")


def fig_5_4():
    """能力沉淀三级跳。"""
    h = 380
    b = [head("图 5-4 · 组织视角", "能力沉淀三级跳：从省时间到留能力")]
    steps = [
        (48, "一个任务", "周报汇总跑通", "小林每周省 30 分钟", GOLDL, GOLD),
        (315, "一套技能", "配置成标准技能", "全公司 N × 30 分钟", BLUEL, BLUE),
        (582, "一项制度", "说明书·模板·分工线沉淀", "人走了，能力还在", GREENL, GREEN),
    ]
    for x, t, d1, d2, bg, fg in steps:
        b.append(rect(x, 116, 250, 160, CARD, fg, 14, 1.6))
        b.append(circle(x + 125, 160, 26, bg))
        b.append(txt(x + 125, 167, t[2], 15, fg, 700, "middle"))
        b.append(txt(x + 125, 210, t, 17, INK, 700, "middle"))
        b.append(txt(x + 125, 236, d1, 12.5, SUB, 500, "middle"))
        b.append(txt(x + 125, 258, d2, 12.5, INK, 600, "middle"))
    b.append(arrow(298, 196, 315, 196, GOLD, 2))
    b.append(arrow(565, 196, 582, 196, GOLD, 2))
    b.append(rect(48, 304, W - 96, 44, GOLDL, None, 10))
    b.append(txt(66, 332,
                 "行政是全公司的 AI 落地样板间：跑通三级跳，后面每个部门都有现成路径可抄",
                 14.5, INK, 600))
    return wrap(h, "".join(b), "能力沉淀三级跳")


def main():
    figs = [
        ("fig-5-1.svg", fig_5_1, "行政任务地图"),
        ("fig-5-2.svg", fig_5_2, "会议三段九步"),
        ("fig-5-3.svg", fig_5_3, "任务说明书七要素"),
        ("fig-5-4.svg", fig_5_4, "能力沉淀三级跳"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 5 章配图")


if __name__ == "__main__":
    main()
