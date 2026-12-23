# -*- coding: utf-8 -*-
"""配图越界自检工具：python3 code/check_figures.py 5 6 7

对 assets/fig-N-*.svg 做文字宽度估算与画布边界检查。
"""
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent.parent
W = 880
NS = "{http://www.w3.org/2000/svg}"


def text_width(s, size):
    total = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            total += size
        elif ch == " ":
            total += size * 0.28
        else:
            total += size * 0.56
    return total


def main():
    chapters = sys.argv[1:] or [str(i) for i in range(1, 13)]
    issues = []
    n = 0
    for c in chapters:
        for p in sorted((BASE / "assets").glob(f"fig-{c}-*.svg")):
            n += 1
            root = ET.fromstring(p.read_text(encoding="utf-8"))
            h = float(root.get("height"))
            for t in root.iter(NS + "text"):
                s = "".join(t.itertext()) or ""
                size = float(t.get("font-size", 16))
                w = text_width(s, size)
                x, y = float(t.get("x")), float(t.get("y"))
                a = t.get("text-anchor", "start")
                left = x - w if a == "end" else (x - w/2 if a == "middle" else x)
                right = left + w
                if right > W - 10 or left < 6:
                    issues.append(f"{p.name}: 越界 [{left:.0f},{right:.0f}] «{s}»")
                if y > h - 4:
                    issues.append(f"{p.name}: 垂直越界 y={y:.0f} «{s}»")
    print(f"检查 {n} 张图")
    print("\n".join(issues) if issues else "全部通过越界自检")
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
