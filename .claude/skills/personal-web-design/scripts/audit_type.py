"""Type and colour audit for the personal site.

Usage: python3 audit_type.py FILE.html [FILE.css ...]

Lists the font sizes and families used and checks them against the rules in
SKILL.md: the 12/13/15/17/22/36 px scale (16 and 30 allowed as phone variants),
nothing under 12 px, and 4.5:1 contrast for grey and link text on the paper
background. The palette is read from the CSS custom properties.
"""
import re
import sys

SCALE = {12, 13, 15, 17, 22, 36}
PHONE = {16, 30}
PAPER_FALLBACK = "#f7f5ef"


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


def main(paths):
    css = ""
    for p in paths:
        text = open(p, encoding="utf-8").read()
        blocks = re.findall(r"<style[^>]*>(.*?)</style>", text, re.S)
        css += "\n".join(blocks) if blocks else text

    problems = []
    sizes = sorted({float(s) for s in re.findall(r"font-size:\s*([\d.]+)px", css)})
    print("font sizes:", ", ".join(f"{s:g}px" for s in sizes))
    for s in sizes:
        if s < 12:
            problems.append(f"{s:g}px is below the 12px floor")
        elif s not in SCALE and s not in PHONE:
            problems.append(f"{s:g}px is off the 12/13/15/17/22/36 scale")

    families = sorted(set(m.strip() for m in re.findall(r"font-family:\s*([^;}]+)", css)))
    print("font families:", "; ".join(families))

    tokens = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{3,6})", css))
    paper = tokens.get("paper", PAPER_FALLBACK)
    for name in ("ink", "muted", "link", "accent"):
        if name in tokens:
            ratio = contrast(tokens[name], paper)
            print(f"--{name} {tokens[name]} on paper: {ratio:.2f}:1")
            if name != "accent" and ratio < 4.5:
                problems.append(f"--{name} is {ratio:.2f}:1, under 4.5:1 for text")
    if "accent" in tokens:
        print("  (--accent is for markers/borders only, never text)")

    if re.search(r"<u>|text-decoration:\s*underline(?![^}]*:hover)", css):
        print("note: underline found; allowed only for links on hover and hover-reveal affordances")

    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    print("\nOK: type scale and contrast follow the rules")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
