"""Type and colour audit for a web page, following SKILL.md.

Usage:
  python3 audit_type.py PAGE.html [extra.css ...] [--scale 12,13,15,17,22,36]

Reports the font sizes and families in use. Flags:
  - sizes under 12px
  - sizes off the declared --scale, if one is given
  - sizes 1px or less apart, unless both are on the declared scale
    (Refactoring UI: near-duplicate values are noise)
  - colour custom properties under 4.5:1 against the background (WCAG AA).
    The background is the first of --paper / --bg / --background found,
    else #ffffff.
Exit code 1 if anything is flagged.
"""
import re
import sys


def luminance(hex_colour):
    h = hex_colour.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    la, lb = sorted([luminance(a), luminance(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main(argv):
    scale = None
    if "--scale" in argv:
        i = argv.index("--scale")
        scale = {float(x) for x in argv[i + 1].split(",")}
        argv = argv[:i] + argv[i + 2:]
    if not argv:
        print(__doc__)
        return 2

    css = ""
    for p in argv:
        text = open(p, encoding="utf-8").read()
        blocks = re.findall(r"<style[^>]*>(.*?)</style>", text, re.S)
        css += "\n".join(blocks) if blocks else text

    problems = []
    sizes = sorted({float(s) for s in re.findall(r"font-size:\s*([\d.]+)px", css)})
    print(f"font sizes ({len(sizes)}):", ", ".join(f"{s:g}px" for s in sizes))
    for s in sizes:
        if s < 12:
            problems.append(f"{s:g}px is below 12px")
        if scale is not None and s not in scale:
            problems.append(f"{s:g}px is off the declared scale")
    for a, b in zip(sizes, sizes[1:]):
        if scale is not None and a in scale and b in scale:
            continue  # both deliberately on the declared scale
        if b - a <= 1:
            problems.append(f"{a:g}px and {b:g}px are near-duplicates")

    families = sorted({m.strip() for m in re.findall(r"font-family:\s*([^;}]+)", css)})
    print(f"font families ({len(families)}):", "; ".join(families))

    tokens = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{3,6})\b", css))
    bg = next((tokens[k] for k in ("paper", "bg", "background") if k in tokens), "#ffffff")
    print(f"background: {bg}")
    for name, value in tokens.items():
        if value == bg:
            continue
        ratio = contrast(value, bg)
        tag = "" if ratio >= 4.5 else "  <- below 4.5:1: markers/borders/fills only, not text"
        print(f"  --{name} {value}: {ratio:.2f}:1{tag}")

    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
