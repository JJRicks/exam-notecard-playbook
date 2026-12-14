#!/usr/bin/env python3
"""rule_check.py CARD.pdf [--page N]

Where are the vertical rules of a card, and do they clear the text?

Reads the rules from the page drawing (pdftocairo -svg) and the text columns from the word boxes
(pdftotext -bbox), all in PDF points from the left edge. For each rule it prints the ink span, the
vertical extent, the text edge on either side, the centre of that gap, and the clearance.
Exit status 1 if text reaches a rule.

Run it on every build. A rule lying on the line ends changes no line break and no character count,
so no other tool notices it, and in a tile it looks like a column edge. On the solid layout expect
0.5 to 0.6 pt of clearance on both sides of each rule, and each rule on its gap centre.

Word boxes are advance widths, not ink: tools/rule_ink.py repeats the test on the rendered page.
Needs poppler (pdftocairo, pdftotext).
"""
import html
import os
import re
import subprocess
import sys
import tempfile


def rules_from_svg(pdf, page):
    """Vertical strokes longer than half the page: (x, stroke width, y top, y bottom), PDF pt."""
    with tempfile.TemporaryDirectory() as d:
        svg = os.path.join(d, "p.svg")
        subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), pdf, svg], check=True)
        s = open(svg, encoding="utf-8", errors="replace").read()
    W, H = [float(v) for v in re.search(r'viewBox="([\d.\- ]+)"', s).group(1).split()[2:4]]
    out = []
    for tag in re.findall(r'<path\b[^>]*>', s):
        d = re.search(r'\bd="([^"]+)"', tag)
        if not d or "stroke-width" not in tag:
            continue
        nums = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?(?:e-?\d+)?', d.group(1))]
        cmds = re.findall(r'[MLHVCZmlhvcz]', d.group(1))
        if cmds[:2] != ['M', 'L'] or len(nums) != 4:
            continue
        x0, y0, x1, y1 = nums
        a, b, c, e, tx, ty = 1, 0, 0, 1, 0, 0
        tr = re.search(r'transform="matrix\(([^)]+)\)"', tag)
        if tr:
            a, b, c, e, tx, ty = [float(v) for v in re.split(r'[ ,]+', tr.group(1).strip())]
        X0, Y0 = a * x0 + c * y0 + tx, b * x0 + e * y0 + ty
        X1, Y1 = a * x1 + c * y1 + tx, b * x1 + e * y1 + ty
        sw = float(re.search(r'stroke-width[:=]"?\s*([\d.]+)', tag).group(1)) * abs(a)
        if abs(X0 - X1) < 0.01 and abs(Y0 - Y1) > 0.5 * H:
            out.append((X0, sw, min(Y0, Y1), max(Y0, Y1)))
    return W, H, sorted(out)


def words(pdf, page):
    t = subprocess.run(["pdftotext", "-bbox", "-f", str(page), "-l", str(page), pdf, "-"],
                       capture_output=True, text=True, check=True).stdout
    pat = r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>'
    return [(float(a), float(b), float(c), float(d), html.unescape(w)) for a, b, c, d, w in re.findall(pat, t)]


def main():
    pdf = sys.argv[1]
    page = int(sys.argv[sys.argv.index("--page") + 1]) if "--page" in sys.argv else 1
    W, H, rules = rules_from_svg(pdf, page)
    ws = words(pdf, page)
    print(f"page {W:.2f} x {H:.2f} PDF pt; {len(rules)} vertical rules; {len(ws)} words")
    num = lambda v, sign="": "n/a" if v is None else format(v, sign + ".2f")
    bad = 0
    for x, sw, y0, y1 in rules:
        lo, hi = x - sw / 2, x + sw / 2
        left = [w for w in ws if x - 6 < w[2] <= x + 3 and w[0] < x - 3]    # words that end near the rule
        right = [w for w in ws if x - 3 <= w[0] < x + 6 and w[2] > x + 3]   # words that start near it
        ledge = max((w[2] for w in left), default=None)
        redge = min((w[0] for w in right), default=None)
        cl = None if ledge is None else lo - ledge
        cr = None if redge is None else redge - hi
        flag = []
        if cl is not None and cl < 0.1:
            flag.append(f"LEFT TEXT REACHES THE RULE on {sum(1 for w in left if w[2] > lo)} lines")
        if cr is not None and cr < 0.1:
            flag.append(f"RIGHT TEXT REACHES THE RULE on {sum(1 for w in right if w[0] < hi)} lines")
        bad += bool(flag)
        gap = None if None in (ledge, redge) else (ledge + redge) / 2
        print(f"rule at x={x:.3f} (ink {lo:.3f} to {hi:.3f}; y {y0:.2f} to {y1:.2f} of {H:.2f}): "
              f"text ends {num(ledge)}, starts {num(redge)}, gap centre {num(gap)}; "
              f"clearance left {num(cl, '+')}, right {num(cr, '+')}"
              + ("   <-- " + "; ".join(flag) if flag else "   ok"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
