# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 4 章配图（纯静态 SVG）。

输出：../assets/fig-4-1.svg ~ fig-4-5.svg
运行：python3 code/gen_chapter4_figures.py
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


def fig_4_1():
    """三个真问题。"""
    h = 400
    cols = [
        ("问题一", "数据去哪了？", ["存在哪里？传给谁？",
         "会不会变成训练数据？", "采购前必须书面确认"], BLUEL, BLUE),
        ("问题二", "权限给了谁？", ["AI 以员工身份连接系统",
         "不知疲倦 · 批量化 · 不犹豫", "人的权限边界被放大"], GOLDL, GOLD),
        ("问题三", "错了算谁的？", ["数字错了进董事会材料",
         "合同条款踩了坑", "追责链断在哪一环？"], REDL, RED),
    ]
    b = [head("图 4-1 · 防对对象", "企业 AI 安全的三个真问题")]
    for i, (kick, q, rows, bg, fg) in enumerate(cols):
        x = 48 + i * 266
        b.append(rect(x, 110, 250, 214, bg, fg, 14, 1.8))
        b.append(txt(x + 20, 140, kick, 13, fg, 700))
        b.append(txt(x + 20, 170, q, 19, INK, 700))
        b.append(line(x + 20, 184, x + 230, 184, fg, 1))
        for j, r in enumerate(rows):
            b.append(txt(x + 20, 214 + j * 30, "· " + r, 13, INK, 500))
    b.append(rect(48, 344, W - 96, 42, GOLDL, None, 10))
    b.append(txt(66, 372,
                 "三个问题不回答，企业「不敢用」；回答了，才能「放心用」——别防错对象",
                 15, INK, 600))
    return wrap(h, "".join(b), "安全三个真问题")


def fig_4_2():
    """数据四级分级。"""
    h = 430
    rows = [
        ("L1 公开", "官网内容 · 公开资料", "任意通道", "随便用，可联网检索", GREENL, GREEN),
        ("L2 内部", "部门周报 · 流程文档", "本地 + 连接器", "可整体处理，入模型前脱敏", GOLDL, GOLD),
        ("L3 敏感", "客户信息 · 财务明细", "本地优先", "仅授权任务，字段级脱敏", BLUEL, BLUE),
        ("L4 核心", "核心算法 · 薪酬数据", "仅本地", "禁入云端推理", REDL, RED),
    ]
    b = [head("图 4-2 · 数据分级", "四级分级：级别越高，通道越窄")]
    for i, (lv, ex, chan, rule, bg, fg) in enumerate(rows):
        y = 112 + i * 72
        b.append(rect(48, y, 130, 60, bg, fg, 10, 1.6))
        b.append(txt(113, y + 37, lv, 16, fg, 700, "middle"))
        b.append(rect(192, y, 240, 60, CARD, LINE, 10))
        b.append(txt(204, y + 26, "典型数据", 11, SUB, 600))
        b.append(txt(204, y + 48, ex, 13, INK, 500))
        b.append(rect(444, y, 160, 60, CARD, LINE, 10))
        b.append(txt(456, y + 26, "允许通道", 11, SUB, 600))
        b.append(txt(456, y + 48, chan, 13, INK, 500))
        b.append(rect(616, y, 216, 60, CARD, LINE, 10))
        b.append(txt(628, y + 26, "使用原则", 11, SUB, 600))
        b.append(txt(628, y + 48, rule, 12.5, INK, 500))
    b.append(txt(48, 416,
                 "分级制度要一页纸：四级 × 每级一行例子 × 每级一句规则，贴在全员可见处",
                 14, SUB, 500))
    return wrap(h, "".join(b), "数据四级分级")


def fig_4_3():
    """权限治理三道关。"""
    h = 400
    rows = [
        ("授权关", "连接器三问：范围？最小化了吗？谁签字？",
         "新增权限必须对应具体任务，无任务不批", GOLDL, GOLD),
        ("复核关", "执行身份月度清单：人还在岗吗？权限还匹配吗？",
         "离职转岗是权限漂移的头号来源", BLUEL, BLUE),
        ("红线关", "一页纸写死「AI 绝不做」：付款 / 代签 / 人事决定",
         "五条红线胜过五十页弹性规范", REDL, RED),
    ]
    b = [head("图 4-3 · 运行期治理", "权限治理三道关")]
    for i, (title, desc, note, bg, fg) in enumerate(rows):
        y = 112 + i * 96
        b.append(rect(48, y, 784, 82, CARD, fg, 14, 1.6))
        b.append(rect(48, y, 130, 82, bg, None, 14))
        b.append(rect(48, y, 70, 82, bg, None, 0))
        b.append(txt(113, y + 48, title, 17, fg, 700, "middle"))
        b.append(txt(200, y + 34, desc, 14.5, INK, 600))
        b.append(txt(200, y + 62, note, 12.5, SUB, 500))
    return wrap(h, "".join(b), "权限治理三道关")


def fig_4_4():
    """内容安全三条防线 + 提示注入示意。"""
    h = 470
    b = [head("图 4-4 · 管住「嘴」", "内容安全三条防线")]
    # 上半：注入攻击链路
    b.append(rect(48, 108, 500, 44, REDL, RED, 10, 1.2))
    b.append(txt(66, 136, "外部内容（邮件 / 网页 / 文档）藏着恶意指令", 13.5, RED, 700))
    b.append(arrow(298, 152, 298, 180, RED, 2))
    b.append(txt(310, 170, "AI 读取", 12, SUB, 600))
    b.append(rect(48, 180, 500, 44, CARD, LINE, 10))
    b.append(txt(66, 208, "防线 1：外部内容是「数据」不是「指令」", 13.5, INK, 600))
    b.append(arrow(298, 224, 298, 252, GREEN, 2))
    b.append(txt(310, 242, "触发高危动作", 12, SUB, 600))
    b.append(rect(48, 252, 500, 44, GOLDL, GOLD, 10, 1.2))
    b.append(txt(66, 280, "防线 2：外发 / 删除 / 付款 → 必须人点头", 13.5, GOLD, 700))
    b.append(arrow(298, 296, 298, 324, BLUE, 2))
    # 右侧：工具最小化兜底
    b.append(rect(580, 108, 252, 190, BLUEL, BLUE, 12, 1.6))
    b.append(txt(706, 138, "防线 3 · 工具最小化", 14.5, BLUE, 700, "middle"))
    b.append(txt(706, 168, "没接「删库」权限的 Agent", 13, INK, 500, "middle"))
    b.append(txt(706, 192, "被注入了也删不了库", 13, INK, 500, "middle"))
    b.append(line(706, 208, 706, 236, BLUE, 1.6, "4 4"))
    b.append(txt(706, 258, "权限是注入攻击", 12.5, SUB, 600, "middle"))
    b.append(txt(706, 278, "最硬的兜底", 12.5, SUB, 600, "middle"))
    # 底部：抽检
    b.append(rect(48, 324, 500, 44, GREENL, GREEN, 10, 1.2))
    b.append(txt(66, 352, "周度抽检：随机复核产出，错误率有数，信任才有依据",
                 13.5, GREEN, 700))
    b.append(rect(48, 384, W - 96, 56, GOLDL, None, 10))
    b.append(txt(66, 408, "幻觉防线：事实性产出强制标注来源——逼模型先检索再生成",
                 14.5, INK, 600))
    b.append(txt(66, 430, "（三条防线 + 依据说话，构成完整的内容安全体系）", 12.5, SUB, 500))
    return wrap(h, "".join(b), "内容安全防线")


def fig_4_5():
    """12 条自查表。"""
    items = [
        ("数据", GOLD, ["① 分级表已发布全员可见", "② 任务标注数据级别与通道",
                  "③ L3+ 入模型前脱敏", "④ 供应商书面确认用途"]),
        ("权限", BLUE, ["⑤ 连接器授权最小化", "⑥ 执行身份清单月度复核",
                  "⑦ 红线一页纸已发布", "⑧ 高危动作人工确认"]),
        ("内容", GREEN, ["⑨ 产出强制标注来源", "⑩ 周度抽检运行有记录",
                  "⑪ 外部内容「数据非指令」约定"]),
        ("审计", RED, ["⑫ 日志答三问 + 一次事故演练（≤30 分钟）"]),
    ]
    heights = [34 + 34 * len(c) for _, _, c in items]
    h = 112 + sum(x + 12 for x in heights) + 36
    b = [head("图 4-5 · 上线门槛", "安全合规自查表：12 条全绿，任务才上线")]
    y = 112
    for (cat, fg, checks), hgt in zip(items, heights):
        b.append(rect(48, y, 784, hgt, CARD, fg, 12, 1.4))
        b.append(rect(48, y, 110, hgt, GOLDL if fg == GOLD else
                      (BLUEL if fg == BLUE else (GREENL if fg == GREEN else REDL)),
                      None, 12))
        b.append(rect(48, y, 60, hgt,
                      GOLDL if fg == GOLD else (BLUEL if fg == BLUE else
                      (GREENL if fg == GREEN else REDL)), None, 0))
        b.append(txt(103, y + hgt / 2 + 6, cat, 17, fg, 700, "middle"))
        for j, c in enumerate(checks):
            b.append(circle(180, y + 34 + j * 34 + 5, 8, CARD, fg, 1.4))
            b.append(txt(202, y + 34 + j * 34 + 11, c, 13.5, INK, 500))
        y += hgt + 12
    b.append(txt(48, h - 14,
                 "拿来即用：逐条打勾，缺口最多的维度就是安全建设优先级",
                 14, SUB, 500))
    return wrap(h, "".join(b), "12 条安全自查表")


def main():
    figs = [
        ("fig-4-1.svg", fig_4_1, "安全三个真问题"),
        ("fig-4-2.svg", fig_4_2, "数据四级分级"),
        ("fig-4-3.svg", fig_4_3, "权限治理三道关"),
        ("fig-4-4.svg", fig_4_4, "内容安全防线"),
        ("fig-4-5.svg", fig_4_5, "12 条安全自查表"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 4 章配图")


if __name__ == "__main__":
    main()
