# -*- coding: utf-8 -*-
"""截取 WorkBuddy 真实界面截图（只按快门，不代输入、不代发送）。

用法：
    python3 code/capture_workbuddy_ui.py --tag prompt     # 提示词已粘贴、未发送时
    python3 code/capture_workbuddy_ui.py --tag result     # 结果已生成时
    python3 code/capture_workbuddy_ui.py --tag prompt --full-only   # 只存全屏原图供复核

输出：
    assets/guide-05-ui-prompt.png / guide-05-ui-result.png
    全屏原图另存 /tmp/wb-ui-<tag>-full.png（不进仓库）

工作方式（自适应窗口布局，不依赖固定坐标）：
  1. swift code/wb_window_bounds.swift 用 CoreGraphics 列出屏幕窗口；
  2. 找出 owner/name 含 WorkBuddy / CodeBuddy / Electron 且面积最大的主窗口；
  3. screencapture -l <windowid> -o 只截该窗口（自动排除桌面、其他应用、额度浮层）；
  4. 在窗口图内裁掉左侧约 20% 的私人任务列表，只留对话区与输入框；
  5. 找不到窗口时回退全屏 + --crop 固定裁切，并给出警告。

隐私：每次截图后请用 ViewImage 复核一次，确认无私人信息再用于书稿。
"""
import argparse
import subprocess
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
SWIFT = BASE / "code" / "wb_window_bounds.swift"

# 回退用：2026-11-11 早上 1920x1080 布局下的有效对话区（按参考分辨率缩放）
DEFAULT_CROP = (550, 20, 1440, 1000)
REF_SCREEN = (1920, 1080)


def scaled_crop(crop, size):
    """把参考分辨率下的裁切框按当前屏幕比例缩放。"""
    w, h = size
    x1, y1, x2, y2 = crop
    return (int(x1 * w / REF_SCREEN[0]), int(y1 * h / REF_SCREEN[1]),
            int(x2 * w / REF_SCREEN[0]), int(y2 * h / REF_SCREEN[1]))


def parse_crop(s):
    parts = [int(x) for x in s.split(",")]
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("crop 需为 x1,y1,x2,y2")
    return tuple(parts)


def list_windows():
    r = subprocess.run(["swift", str(SWIFT)], capture_output=True,
                       text=True, timeout=40)
    out = []
    for line in r.stdout.splitlines():
        p = line.split("|")
        if len(p) != 7:
            continue
        try:
            out.append(dict(num=int(p[0]), owner=p[1], name=p[2],
                             x=int(p[3]), y=int(p[4]),
                             w=int(p[5]), h=int(p[6])))
        except ValueError:
            continue
    return out


def find_workbuddy(wins):
    keys = ("workbuddy", "codebuddy", "electron")
    cand = [w for w in wins
            if any(k in (w["owner"] + " " + w["name"]).lower() for k in keys)
            and w["w"] > 600 and w["h"] > 500]
    return max(cand, key=lambda z: z["w"] * z["h"]) if cand else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", choices=["prompt", "result"], default="prompt")
    ap.add_argument("--crop", type=parse_crop, default=DEFAULT_CROP,
                    help="回退时全屏裁切区域 x1,y1,x2,y2")
    ap.add_argument("--left-cut", type=float, default=0.20,
                    help="窗口图裁掉左侧比例（默认 0.20，去私人任务栏）")
    ap.add_argument("--full-only", action="store_true", help="只保存全屏原图")
    args = ap.parse_args()

    full = Path(f"/tmp/wb-ui-{args.tag}-full.png")
    subprocess.run(["screencapture", "-x", "-t", "png", str(full)], check=True)
    if not full.is_file():
        raise SystemExit("screencapture 未生成文件")
    print(f"全屏原图: {full}  {Image.open(full).size}")

    if args.full_only:
        print("已保留全屏原图供布局复核（未裁切、未写入 assets）")
        return

    win = find_workbuddy(list_windows())
    if win:
        single = Path(f"/tmp/wb-ui-{args.tag}-window.png")
        subprocess.run(["screencapture", "-l", str(win["num"]), "-o", "-x",
                        "-t", "png", str(single)], check=True)
        im = Image.open(single).convert("RGB")
        print(f"WorkBuddy 主窗口: id={win['num']} "
              f"{win['w']}x{win['h']} @ ({win['x']},{win['y']}) → 单窗口图 {im.size}")
        im = im.crop((int(im.width * args.left_cut), 0, im.width, im.height))
        mode = "单窗口精截"
    else:
        im = Image.open(full).convert("RGB")
        x1, y1, x2, y2 = scaled_crop(args.crop, im.size)
        if x2 > im.width or y2 > im.height:
            raise SystemExit(f"裁切区域超出屏幕 {im.size}: {(x1, y1, x2, y2)}")
        im = im.crop((x1, y1, x2, y2))
        mode = f"全屏回退裁切 {x1,y1,x2,y2}"
        print("⚠️ 未在当前屏幕找到 WorkBuddy 主窗口——请把 WorkBuddy 切到前台再截；"
              "本次已用全屏回退，请务必复核内容。")

    out = ASSETS / f"guide-05-ui-{args.tag}.png"
    ASSETS.mkdir(parents=True, exist_ok=True)
    im.save(out, "PNG", optimize=True)
    print(f"裁切图: {out.relative_to(BASE)}  {im.size}  "
          f"({out.stat().st_size / 1024:.0f} KB)  [{mode}]")
    print("⚠️ 请用 ViewImage 复核此图无私人信息后，再用于书稿。")


if __name__ == "__main__":
    main()
