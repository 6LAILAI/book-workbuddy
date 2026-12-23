# -*- coding: utf-8 -*-
"""生成《WorkBuddy 实战手册 · 企业版》第 3 章配图（纯静态 SVG）。

输出：../assets/fig-3-1.svg ~ fig-3-6.svg
运行：python3 code/gen_chapter3_figures.py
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


def fig_3_1():
    """部署前三问。"""
    h = 400
    cols = [
        ("问题一", "谁在用？", ["「全公司」= 没人用",
         "圈定最小可用人群", "一个部门 / 5 人 / 甚至 3 人"], BLUEL, BLUE),
        ("问题二", "干什么？", ["不是「提效」这种词",
         "1–3 个四问全过的任务", "验收标准有数字锚点"], GOLDL, GOLD),
        ("问题三", "数据怎么流？", ["输入在哪个系统？",
         "输出落到哪里？", "碰不碰敏感数据？"], GREENL, GREEN),
    ]
    b = [head("图 3-1 · 动手之前", "三个前置问题：答清楚之前，采购都是赌博")]
    for i, (kick, q, rows, bg, fg) in enumerate(cols):
        x = 48 + i * 266
        b.append(rect(x, 110, 250, 214, bg, fg, 14, 1.8))
        b.append(txt(x + 20, 140, kick, 13, fg, 700))
        b.append(txt(x + 20, 170, q, 20, INK, 700))
        b.append(line(x + 20, 184, x + 230, 184, fg, 1))
        for j, r in enumerate(rows):
            b.append(txt(x + 20, 214 + j * 30, "· " + r, 13.5, INK, 500))
    b.append(rect(48, 344, W - 96, 42, GOLDL, None, 10))
    b.append(txt(66, 372,
                 "三个答案决定后面每个选择：产品形态、权限设计、连接顺序、验收口径",
                 15, INK, 600))
    return wrap(h, "".join(b), "部署前三问")


def fig_3_2():
    """自建 vs 采购。"""
    h = 450
    b = [head("图 3-2 · 路线选择", "自建买面粉，采购买面包")]
    cols = [
        (48, "自建路线", "调 API + 自研工具层", BLUEL, BLUE,
         [("首次见效", "3–6 个月起步"), ("前期投入", "研发人力 + 基础设施"),
          ("定制自由度", "完全可控"), ("适合谁", "有研发团队的平台型公司")]),
        (442, "采购成品", "WorkBuddy 类 Agent 产品", GOLDL, GOLD,
         [("首次见效", "1–2 周跑通首个任务"), ("前期投入", "订阅费 / 按量付费"),
          ("定制自由度", "配置化为主"), ("适合谁", "快速见效的绝大多数企业")]),
    ]
    for x, title, sub, bg, fg, rows in cols:
        b.append(rect(x, 110, 390, 52, bg, fg, 12, 1.6))
        b.append(txt(x + 16, 133, title, 17, fg, 700))
        b.append(txt(x + 16, 152, sub, 12, SUB, 500))
        for j, (k, v) in enumerate(rows):
            y = 172 + j * 42
            b.append(rect(x, y, 390, 36, CARD, LINE, 8))
            b.append(txt(x + 16, y + 24, k, 13.5, SUB, 600))
            b.append(txt(x + 130, y + 24, v, 14, INK, 600))
    b.append(arrow(438, 240, 442, 240, GOLD, 2))
    b.append(rect(48, 352, W - 96, 56, GOLDL, GOLD, 10, 1.2))
    b.append(txt(440, 376, "推荐路径：先采购快速见效 → 长尾系统用 MCP 自建补缺",
                 15, INK, 700, "middle"))
    b.append(txt(440, 398, "「混合」不是和稀泥，是先面包后面粉的正确顺序",
                 13, SUB, 500, "middle"))
    return wrap(h, "".join(b), "自建与采购对比")


def fig_3_3():
    """桌面 + 云端部署形态与三条数据通道。"""
    h = 470
    b = [head("图 3-3 · 部署形态", "桌面 + 云端混合：三条数据通道，三种管控")]
    b.append(rect(48, 116, 330, 150, CARD, BLUE, 14, 1.8))
    b.append(txt(213, 144, "桌面客户端（员工电脑）", 16, BLUE, 700, "middle"))
    for j, s in enumerate(["本地文件读写", "办公文档处理", "浏览器操作"]):
        b.append(rect(72, 158 + j * 34, 282, 26, BLUEL, None, 7))
        b.append(txt(213, 176 + j * 34, s, 13, INK, 600, "middle"))
    b.append(rect(502, 116, 330, 150, CARD, GOLD, 14, 1.8))
    b.append(txt(667, 144, "云端服务", 16, GOLD, 700, "middle"))
    for j, s in enumerate(["大模型调用", "连接器中转", "企业数据同步"]):
        b.append(rect(526, 158 + j * 34, 282, 26, GOLDL, None, 7))
        b.append(txt(667, 176 + j * 34, s, 13, INK, 600, "middle"))
    b.append(arrow(378, 174, 502, 174, GOLD, 2))
    b.append(arrow(502, 206, 378, 206, BLUE, 2))
    b.append(txt(440, 164, "推理请求", 12, SUB, 600, "middle"))
    b.append(txt(440, 222, "结果返回", 12, SUB, 600, "middle"))
    chans = [
        ("本地通道", GREEN, GREENL, "本机文件 · 敏感数据不出本机，随员工电脑权限隔离"),
        ("连接器通道", GOLD, GOLDL, "飞书 / 文档 / 会议 / 邮箱 · 按授权范围最小化 + 账号审计"),
        ("模型通道", BLUE, BLUEL, "推理请求 · 明确允许进入的内容，选有企业承诺的服务"),
    ]
    for j, (name, fg, bg, desc) in enumerate(chans):
        y = 292 + j * 50
        b.append(rect(48, y, 130, 38, bg, fg, 10, 1.4))
        b.append(txt(113, y + 25, name, 14, fg, 700, "middle"))
        b.append(txt(194, y + 25, desc, 13.5, INK, 500))
    b.append(txt(48, 458,
                 "部署的本质是数据分级：不同敏感级的数据，走不同的通道、配不同的管控",
                 14, SUB, 500))
    return wrap(h, "".join(b), "部署形态与数据通道")


def fig_3_4():
    """权限三层。"""
    h = 440
    rows = [
        ("①", "角色分层", "管理员（账号·连接器·红线） / 配置者（建任务·写规则） / 使用者（领任务·反馈）",
         GOLDL, GOLD),
        ("②", "执行身份与最小权限", "任务挂在谁名下就以谁的身份执行；只给必需权限，多一分都不给",
         BLUEL, BLUE),
        ("③", "留痕与审计", "能答三问：什么时候、以谁的身份、对什么数据做了什么",
         GREENL, GREEN),
    ]
    b = [head("图 3-4 · 权限设计", "三层不能少：角色、身份、留痕")]
    for i, (num, title, desc, bg, fg) in enumerate(rows):
        y = 112 + i * 102
        b.append(rect(48, y, 784, 88, CARD, fg, 14, 1.6))
        b.append(circle(96, y + 44, 24, bg))
        b.append(txt(96, y + 52, num, 16, fg, 700, "middle"))
        b.append(txt(140, y + 38, title, 18, INK, 700))
        b.append(txt(140, y + 68, desc, 13.5, SUB, 500))
    b.append(rect(48, 424 - 20, W - 96, 40, REDL, RED, 10, 1.2))
    b.append(txt(440, 428,
                 "底线：没有留痕的能力，不给上线的资格",
                 15, RED, 700, "middle"))
    return wrap(h, "".join(b), "权限三层设计")


def fig_3_5():
    """连接清单四象限。"""
    h = 440
    b = [head("图 3-5 · 连接优先级", "连接清单四象限：先做高频浅交互")]
    x0, y0, qw, qh = 150, 112, 316, 122
    quads = [
        (x0, y0, GOLDL, GOLD, "高频浅交互 · 第一批", "文档协作 / IM / 日历 / 邮箱"),
        (x0 + qw + 8, y0, BLUEL, BLUE, "高频深交互 · 第二批", "CRM / ERP / 财务系统"),
        (x0, y0 + qh + 8, "#F4F1EB", SUB, "低频交互 · 暂缓", "用时再接，别囤积"),
        (x0 + qw + 8, y0 + qh + 8, "#F4F1EB", SUB, "无交互 · 别碰", "不为连接而连接"),
    ]
    for x, y, bg, fg, t, d in quads:
        b.append(rect(x, y, qw, qh, bg, fg, 12, 1.2))
        b.append(txt(x + 20, y + 52, t, 15.5, fg, 700))
        b.append(txt(x + 20, y + 84, d, 13, INK, 500))
    b.append(txt(60, 172, "频", 16, SUB, 700))
    b.append(txt(60, 192, "次", 16, SUB, 700))
    b.append(txt(60, 146, "高", 13, SUB, 600))
    b.append(txt(60, 290, "低", 13, SUB, 600))
    b.append(txt(460, 400, "数据交互深度：浅  →  深", 13.5, SUB, 600, "middle"))
    b.append(rect(48, 404, W - 96, 30, GOLDL, None, 8))
    b.append(txt(66, 424,
                 "第一版只打通 1–2 个高频浅交互系统：跑通比铺开重要",
                 14, INK, 600))
    return wrap(h, "".join(b), "连接清单四象限")


def fig_3_6():
    """90 天路线图。"""
    h = 430
    b = [head("图 3-6 · 落地节奏", "90 天三阶段：每 30 天一道关卡")]
    b.append(line(48, 116, 832, 116, GOLD, 3))
    phases = [
        (48, "0–30 天 · 试点期", "一个任务跑通", GOLDL, GOLD,
         ["1 个部门 · 5 人以内", "1–3 个四问全过的任务", "打通 1–2 个连接器"],
         "关卡：连续 4 周稳定交付，用户说「别停」"),
        (315, "30–60 天 · 扩展期", "一个部门用开", BLUEL, BLUE,
         ["试点任务 → 标准技能", "增加 2–3 个相邻任务", "骨干升级为配置者"],
         "关卡：非试点用户自发使用"),
        (582, "60–90 天 · 固化期", "一套机制管住", GREENL, GREEN,
         ["权限 · 日志 · 审计例行化", "任务说明书模板沉淀", "向管理层汇报 ROI"],
         "关卡：预算过审，进入复制"),
    ]
    for x, name, goal, bg, fg, rows, gate in phases:
        b.append(circle(x + 16, 116, 8, fg))
        b.append(rect(x, 136, 250, 196, CARD, fg, 14, 1.6))
        b.append(txt(x + 20, 164, name, 15, fg, 700))
        b.append(txt(x + 20, 190, goal, 17, INK, 700))
        b.append(line(x + 20, 202, x + 230, 202, LINE, 1))
        for j, r in enumerate(rows):
            b.append(txt(x + 20, 228 + j * 30, "· " + r, 12.5, INK, 500))
        b.append(rect(x, 344, 250, 46, bg, None, 10))
        wrap_gate = gate.replace("关卡：", "")
        b.append(txt(x + 125, 364, "关卡", 12, fg, 700, "middle"))
        b.append(txt(x + 125, 382, wrap_gate, 11.5, INK, 500, "middle"))
    return wrap(h, "".join(b), "90 天路线图")


def main():
    figs = [
        ("fig-3-1.svg", fig_3_1, "部署前三问"),
        ("fig-3-2.svg", fig_3_2, "自建与采购对比"),
        ("fig-3-3.svg", fig_3_3, "部署形态与数据通道"),
        ("fig-3-4.svg", fig_3_4, "权限三层设计"),
        ("fig-3-5.svg", fig_3_5, "连接清单四象限"),
        ("fig-3-6.svg", fig_3_6, "90 天路线图"),
    ]
    for fn, build, title in figs:
        content = build()
        ET.fromstring(content)
        (OUT / fn).write_text(content, encoding="utf-8")
        print("  +", fn, f"({len(content)} bytes)", title)
    print(f"\n完成，共 {len(figs)} 张第 3 章配图")


if __name__ == "__main__":
    main()
