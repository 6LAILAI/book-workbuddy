# -*- coding: utf-8 -*-
"""把 demo 真实产出的 HTML 渲染成 PNG 截图（Chrome headless + PIL 裁白边）。

用法：python3 code/render_demo_shots.py
输出：assets/guide-05-output-brief.png / guide-05-output-checklist.png
"""
import subprocess
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DEMO = BASE / "examples" / "weekly-report" / "output"
ASSETS = BASE / "assets"
BG = (255, 252, 247)

SHOTS = [
    ("管理层周简报.html", "guide-05-output-brief.png", 1100, 2400),
    ("待核清单.html", "guide-05-output-checklist.png", 1100, 1500),
]


def trim_bottom(png: Path, bg=BG, tol=8, pad=28):
    im = Image.open(png).convert("RGB")
    w, h = im.size
    last = h - 1
    for y in range(h - 1, 0, -1):
        row = [im.getpixel((x, y)) for x in range(0, w, max(1, w // 40))]
        if any(abs(c[0] - bg[0]) > tol or abs(c[1] - bg[1]) > tol
               or abs(c[2] - bg[2]) > tol for c in row):
            last = y
            break
    bottom = min(h, last + pad)
    im.crop((0, 0, w, bottom)).save(png, "PNG", optimize=True)
    return (w, bottom)


def main():
    if not Path(CHROME).is_file():
        raise SystemExit(f"未找到 Chrome: {CHROME}")
    for src, dst, width, height in SHOTS:
        inp = DEMO / src
        if not inp.is_file():
            raise SystemExit(f"缺少产物 {inp}，请先运行 run_weekly_report_demo.py")
        out = ASSETS / dst
        cmd = [CHROME, "--headless", "--disable-gpu", "--no-sandbox",
               "--hide-scrollbars", f"--window-size={width},{height}",
               f"--screenshot={out}", inp.as_uri()]
        r = subprocess.run(cmd, capture_output=True, timeout=90)
        if not out.is_file():
            raise SystemExit(f"渲染失败 {src}: {r.stderr.decode('utf-8', 'replace')[-500:]}")
        size = trim_bottom(out)
        print(f"  + {dst}  {size[0]}x{size[1]}  ({out.stat().st_size / 1024:.0f} KB)  ← {src}")
    print("\n截图均由真实运行产物渲染，非模拟界面。")


if __name__ == "__main__":
    main()
