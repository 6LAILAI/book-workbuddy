# -*- coding: utf-8 -*-
"""
第 5 章实操手册配套：周报汇总真实可运行 demo（纯标准库，零外部依赖）。

用法：
    python3 code/run_weekly_report_demo.py            # 缺数据时自动生成示意数据并跑通
    python3 code/run_weekly_report_demo.py --reset    # 重新生成示意数据后跑通

它真实做的事情：
  1. 在 examples/weekly-report/source/ 生成 12 个部门的示意周报（含 3 类例外）；
  2. 读取并解析三栏（本周进展 / 数据指标 / 风险与求助），没有三栏的标为格式异常；
  3. 与上周简报基线做环比，跳变超过阈值的标为口径存疑；
  4. 列出未交部门，生成《管理层周简报》一页纸 + 《待核清单》+ 运行报告；
  5. 所有输出写进 examples/weekly-report/output/，可直接打开。

注意：数据全部为示意，不对应任何真实企业。这是「跑通流程」的可复现实验，不是产品功能演示。
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from string import Template

BASE = Path(__file__).resolve().parent.parent
DEMO = BASE / "examples" / "weekly-report"
SRC = DEMO / "source"
OUT = DEMO / "output"

DEPTS = ["市场部", "销售部", "产品部", "研发部", "客服部", "财务部",
         "人力资源部", "行政部", "供应链部", "国际业务部", "法务部", "数据部"]
MISSING = {"法务部"}                       # 未交
FORMAT_BAD = {"国际业务部"}                # 格式异常（无三栏）
# 口径存疑不硬编码：一律由环比阈值自动识别（见 THRESHOLD）
THRESHOLD = 0.5                             # 环比超过 ±50% 标注存疑

# 示意数据：部门 -> (进展, 指标, 风险)
CONTENT = {
    "市场部": (["Q4 品牌 campaign 上线，落地 3 场线下活动", "官网改版进入 UAT"],
             [("新增线索", 320, "条"), ("活动触达", 12500, "人次"), ("获客成本", 86, "元")],
             ["华南区物料供应商交期需跟进"]),
    "销售部": (["华东区签约 2 家 KA 客户", "渠道返利政策完成复核"],
             [("本周营收", 980, "万元"), ("新签合同", 14, "份"), ("回款率", 82, "%")],
             ["一单合同条款待法务确认"]),
    "产品部": (["v2.6 需求评审通过", "完成 12 项体验优化"],
             [("需求交付", 18, "项"), ("线上缺陷", 7, "个"), ("需求准时率", 91, "%")],
             []),
    "研发部": (["支付网关重构完成灰度", "核心接口 P99 降至 180ms"],
             [("发布次数", 9, "次"), ("单元测试覆盖", 78, "%"), ("线上故障", 1, "次")],
             ["灰度期间需值守"]),
    "客服部": (["双十一话术库更新", "新增 4 条常见问题"],
             [("咨询量", 2430, "次"), ("一次解决率", 88, "%"), ("平均响应", 42, "秒")],
             []),
    "财务部": (["完成 10 月结账", "费用台账口径核对完成"],
             [("凭证处理", 612, "张"), ("对账差异", 5, "笔"), ("结账准时", 100, "%")],
             ["2 笔跨月差异待采购确认"]),
    "人力资源部": (["完成 6 场校园宣讲", "新人入职流程 v2 上线"],
                [("新入职", 8, "人"), ("面试场次", 34, "场"), ("入职及时率", 95, "%")],
                []),
    "行政部": (["办公楼消防演练完成", "会议室预约系统升级"],
             [("工单处理", 47, "单"), ("会议支持", 23, "场"), ("资产盘点", 100, "%")],
             []),
    "供应链部": (["三家供应商完成季度评审", "安全库存阈值调整"],
              [("到货准时率", 93, "%"), ("缺料预警", 2, "次"), ("采购单", 68, "单")],
              ["一家供应商交期波动"]),
    "国际业务部": (["东南亚渠道洽谈推进中"],
                [("新增询盘", 56, "条")],
                ["汇率波动需关注"]),
    "数据部": (["经营看板口径字典 v1 发布", "完成 3 个部门数据接入"],
             [("接入表", 14, "张"), ("数据任务", 210, "次"), ("任务成功率", 99, "%")],
             []),
}

# 上周基线（用于环比），只列可比指标
BASELINE = {
    "市场部": {"新增线索": 280, "活动触达": 11000, "获客成本": 91},
    "销售部": {"本周营收": 520, "新签合同": 11, "回款率": 80},
    "产品部": {"需求交付": 16, "线上缺陷": 9, "需求准时率": 89},
    "研发部": {"发布次数": 7, "单元测试覆盖": 76, "线上故障": 2},
    "客服部": {"咨询量": 2200, "一次解决率": 86, "平均响应": 47},
    "财务部": {"凭证处理": 580, "对账差异": 8, "结账准时": 100},
    "人力资源部": {"新入职": 6, "面试场次": 30, "入职及时率": 92},
    "行政部": {"工单处理": 42, "会议支持": 20, "资产盘点": 100},
    "供应链部": {"到货准时率": 90, "缺料预警": 3, "采购单": 63},
    "数据部": {"接入表": 12, "数据任务": 190, "任务成功率": 98},
}


def ensure_fixture(reset=False):
    """生成 12 份示意周报 + 上周基线；已存在且不 reset 则跳过。"""
    if SRC.is_dir() and any(SRC.glob("*.md")) and not reset:
        return False
    SRC.mkdir(parents=True, exist_ok=True)
    lines = ["# 上周简报 · 指标基线（示意）", "",
             "> 本文件只用于环比计算，数据为示意。", ""]
    for dept, vals in BASELINE.items():
        lines.append(f"## {dept}")
        for k, v in vals.items():
            lines.append(f"- {k}：{v}")
        lines.append("")
    (SRC / "00-上周简报.md").write_text("\n".join(lines), encoding="utf-8")

    for dept in DEPTS:
        if dept in MISSING:
            continue
        prog, metrics, risks = CONTENT[dept]
        if dept in FORMAT_BAD:
            # 故意写成无三栏的纯文本，模拟「格式换了」
            body = (f"# {dept} 本周情况（示意）\n\n"
                    f"本周{prog[0]}；指标方面，"
                    + "、".join(f"{k} {v}{u}" for k, v, u in metrics)
                    + "。" + (f"风险：{risks[0]}。" if risks else "")
                    + "\n")
        else:
            body = [f"# {dept} 周报 · 2026-W45（示意）", "", "## 本周进展", ""]
            body += [f"- {p}" for p in prog] + ["", "## 数据指标", ""]
            body += [f"- {k}：{v} {u}" for k, v, u in metrics] + ["", "## 风险与求助", ""]
            body += [f"- {r}" for r in risks] if risks else ["- 无"]
            body += [""]
            body = "\n".join(body)
        (SRC / f"{dept}-周报.md").write_text(body, encoding="utf-8")
    return True


def parse_report(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    dept = path.name.replace("-周报.md", "")
    sections = {"本周进展": [], "数据指标": [], "风险与求助": []}
    cur = None
    for raw in text.split("\n"):
        s = raw.strip()
        m = re.match(r"^##\s+(.+)$", s)
        if m:
            cur = m.group(1).strip()
            continue
        if cur in sections and s.startswith("- "):
            sections[cur].append(s[2:].strip())
    has_struct = all(sections[k] for k in sections)
    metrics = []
    for item in sections["数据指标"]:
        m = re.match(r"^(.+?)[：:]\s*([\d.]+)\s*(\S*)$", item)
        if m:
            metrics.append((m.group(1).strip(), float(m.group(2)), m.group(3)))
    return dict(dept=dept, sections=sections, metrics=metrics,
                has_struct=has_struct, raw=text)


def read_baseline() -> dict:
    text = (SRC / "00-上周简报.md").read_text(encoding="utf-8")
    out, cur = {}, None
    for line in text.split("\n"):
        m = re.match(r"^##\s+(.+)$", line.strip())
        if m:
            cur = m.group(1).strip()
            out[cur] = {}
            continue
        m = re.match(r"^-\s*(.+?)[：:]\s*([\d.]+)$", line.strip())
        if m and cur:
            out[cur][m.group(1).strip()] = float(m.group(2))
    return out


def html_page(title: str, inner: str) -> str:
    tpl = Template("""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<title>$title</title><style>
*{box-sizing:border-box}body{margin:0;background:#FFFCF7;color:#2B2620;
font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.75}
.wrap{max-width:820px;margin:0 auto;padding:44px 36px 60px}
.kicker{font-size:12px;font-weight:700;color:#B8702F;letter-spacing:.08em}
h1{font-size:27px;margin:10px 0 4px}h2{font-size:17px;margin:30px 0 10px;
padding-top:12px;border-top:1px solid #E7DFD2}
.meta{font-size:12.5px;color:#7A7065}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:13.5px}
th,td{border:1px solid #E7DFD2;padding:7px 10px;text-align:left}
th{background:#F7EBDC;font-weight:600}tr:nth-child(even) td{background:#FBF6EE}
ul{margin:8px 0;padding-left:22px}li{margin:4px 0}
.warn{background:#F8E9E4;border-left:3px solid #B95843;padding:10px 14px;
border-radius:0 8px 8px 0;margin:10px 0;font-size:13.5px}
.ok{background:#EEF2E4;border-left:3px solid #71854C;padding:10px 14px;
border-radius:0 8px 8px 0;margin:10px 0;font-size:13.5px}
.up{color:#B95843;font-weight:700}.down{color:#71854C;font-weight:700}
footer{margin-top:34px;border-top:1px solid #E7DFD2;padding-top:14px;
font-size:12px;color:#7A7065}
</style></head><body><div class="wrap">$inner</div></body></html>""")
    return tpl.substitute(title=title, inner=inner)


def main() -> None:
    created = ensure_fixture("--reset" in sys.argv)
    OUT.mkdir(parents=True, exist_ok=True)
    log = []

    def say(msg):
        print(msg)
        log.append(msg)

    if created:
        say(f"[准备] 已生成示意数据：{len(list(SRC.glob('*-周报.md')))} 份部门周报 + 1 份上周基线")
    else:
        say(f"[准备] 复用已有示意数据：{len(list(SRC.glob('*-周报.md')))} 份部门周报")

    baseline = read_baseline()
    files = sorted(SRC.glob("*-周报.md"))
    reports = [parse_report(p) for p in files]
    say(f"[收集] 扫描到 {len(reports)} 份周报，应到 {len(DEPTS)} 个部门")

    missing = [d for d in DEPTS if not any(r["dept"] == d for r in reports)]
    bad_format = [r["dept"] for r in reports if not r["has_struct"]]
    say(f"[例外] 未交 {len(missing)} 个（{'、'.join(missing) or '无'}）；"
        f"格式异常 {len(bad_format)} 个（{'、'.join(bad_format) or '无'}）")

    # 环比与存疑
    rows, suspect = [], []
    for r in reports:
        if not r["has_struct"]:
            continue
        base = baseline.get(r["dept"], {})
        for name, val, unit in r["metrics"]:
            prev = base.get(name)
            delta = None if prev in (None, 0) else (val - prev) / prev
            flag = ""
            if delta is not None and abs(delta) >= THRESHOLD:
                flag = "⚠ 口径存疑"
                suspect.append((r["dept"], name, prev, val, unit, delta))
            rows.append((r["dept"], name, prev, val, unit, delta, flag))
    say(f"[校验] 提取指标 {len(rows)} 项；环比跳变 ≥{int(THRESHOLD*100)}% 标注存疑 {len(suspect)} 项")
    for d, n, p, v, u, dl in suspect:
        say(f"        ⚠ {d} / {n}：{p:g} → {v:g} {u}（{dl*100:+.0f}%）")

    # —— 产出 1：管理层周简报（一页纸）——
    highlights = []
    for r in reports:
        if r["has_struct"] and r["sections"]["本周进展"]:
            highlights.append((r["dept"], r["sections"]["本周进展"][0]))
    risks = [(r["dept"], x) for r in reports if r["has_struct"]
             for x in r["sections"]["风险与求助"] if x != "无"]

    b = ['<div class="kicker">WORKBUDDY 实战手册 · 演示产出（示意数据）</div>',
         "<h1>管理层周简报</h1>",
         '<div class="meta">周期：2026-W45 ｜ 生成：'
         + datetime.now().strftime("%Y-%m-%d %H:%M") + ' ｜ 状态：待人工复核</div>',
         "<h2>一、本周要点</h2><ul>"]
    b += [f"<li><b>{d}</b>：{t}</li>" for d, t in highlights]
    b.append("</ul><h2>二、核心指标环比</h2><table><thead><tr>"
             "<th>部门</th><th>指标</th><th>上周</th><th>本周</th><th>环比</th><th>备注</th>"
             "</tr></thead><tbody>")
    for d, n, p, v, u, dl, flag in rows:
        if flag or (dl is not None and abs(dl) >= 0.1):
            cls = "up" if (dl or 0) > 0 else "down"
            delta_s = "—" if dl is None else f'<span class="{cls}">{dl*100:+.0f}%</span>'
            b.append(f"<tr><td>{d}</td><td>{n}</td><td>{p if p is not None else '—'}</td>"
                    f"<td>{v:g} {u}</td><td>{delta_s}</td><td>{flag or '正常'}</td></tr>")
    b.append("</tbody></table>")
    b.append("<h2>三、风险与求助</h2><ul>")
    b += [f"<li><b>{d}</b>：{t}</li>" for d, t in risks] or ["<li>无</li>"]
    b.append("</ul><h2>四、未交与待核</h2>")
    b.append('<div class="warn"><b>未交部门：</b>'
             + ("、".join(missing) or "无") + "（已在简报中标注，未擅自补写）<br>"
             + "<b>格式异常：</b>" + ("、".join(bad_format) or "无")
             + "（保留原文，未改写）<br><b>待核数字：</b>"
             + "、".join(f"{d}/{n}" for d, n, *_ in suspect) + "</div>")
    b.append('<div class="ok">分工线：本简报由脚本生成至「校验」为止，'
             '黄色与 ⚠ 项须经人工复核后方可发送管理层群。</div>')
    b.append("<footer>数据来源：examples/weekly-report/source/（12 份示意周报）｜"
             "生成脚本：code/run_weekly_report_demo.py｜本书配套演示，非真实企业数据</footer>")
    (OUT / "管理层周简报.html").write_text(html_page("管理层周简报", "".join(b)), encoding="utf-8")

    say(f"[产出] 生成 3 个文件 → {OUT.relative_to(BASE)}（管理层周简报 / 待核清单 / 运行报告）")
    say("[完成] 闭环到「校验」为止，等待人工复核后分发")

    # —— 产出 2：待核清单（含运行日志）——
    c = ['<div class="kicker">WORKBUDDY 实战手册 · 演示产出（示意数据）</div>',
         "<h1>待核清单与运行日志</h1>",
         '<div class="meta">供人工复核用 · 未复核前不对外发送</div>',
         "<h2>一、待核项</h2><table><thead><tr><th>类型</th><th>部门 / 指标</th>"
         "<th>详情</th><th>建议动作</th></tr></thead><tbody>"]
    for d in missing:
        c.append(f"<tr><td>未交</td><td>{d}</td><td>本周未收到周报</td>"
                 "<td>提醒一次，10:30 前仍未交则简报标注「未提交」</td></tr>")
    for d in bad_format:
        c.append(f"<tr><td>格式异常</td><td>{d}</td><td>无三栏结构，无法可靠提取指标</td>"
                 "<td>保留原文并标注，不擅自改写</td></tr>")
    for d, n, p, v, u, dl in suspect:
        c.append(f"<tr><td>口径存疑</td><td>{d} / {n}</td>"
                 f"<td>{p:g} → {v:g} {u}（{dl*100:+.0f}%）</td>"
                 "<td>核对是否含新口径或一次性大额，确认后再引用</td></tr>")
    c.append("</tbody></table><h2>二、运行日志（真实输出）</h2><ul>")
    c += [f"<li>{x}</li>" for x in log]
    c.append("</ul><footer>本页由脚本真实运行生成，日志即 stdout 输出；"
              "数据为示意，用于验证流程闭环。</footer>")
    (OUT / "待核清单.html").write_text(html_page("待核清单与运行日志", "".join(c)), encoding="utf-8")

    # —— 产出 3：运行报告 ——
    report = {
        "说明": "第 5 章实操手册配套 demo，数据全部为示意",
        "应到部门数": len(DEPTS),
        "收到周报": len(reports),
        "未交": missing,
        "格式异常": bad_format,
        "提取指标数": len(rows),
        "口径存疑数": len(suspect),
        "风险与求助条数": len(risks),
        "人工投入估算_分钟": 10,
        "对照_上线前_分钟": 40,
        "状态": "已生成初稿，等待人工复核（分工线：AI 到校验为止）",
        "运行日志": log,
    }
    (OUT / "运行报告.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")



if __name__ == "__main__":
    main()
