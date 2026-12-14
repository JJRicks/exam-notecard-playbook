#!/usr/bin/env python3
"""rule_ink.py CARD.pdf [dpi]
Ink-level check of the column rules of a 6x5 solid card. Renders the page (gray, default 2400 dpi), finds each
rule as a pixel column that is dark over nearly the full height, and measures, row by row, the white distance
from the rule to the nearest glyph ink on either side. Prints the smallest distance and the number of pixel rows
in which ink touches the rule or comes within 0.25 pt of it. Exit status 1 if ink touches a rule anywhere.
rule_check.py makes the same test from word boxes in a second; this one looks at the ink itself (overhanging
italics, accents, punctuation), so run it on the final build. Needs poppler, numpy, OpenCV."""
import subprocess, sys, tempfile, os
import cv2
import numpy as np
pdf = sys.argv[1]; dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 2400
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["pdftoppm", "-r", str(dpi), "-gray", "-singlefile", pdf, os.path.join(d, "p")], check=True)
    a = cv2.imread(os.path.join(d, "p.pgm"), cv2.IMREAD_GRAYSCALE)
H, W = a.shape; ppp = dpi / 72.0
dark = a < 128
cols = np.where(dark.mean(axis=0) > 0.97)[0]   # pixel columns dark over (nearly) the full height
groups = []
for c in cols:
    if groups and c - groups[-1][-1] == 1: groups[-1].append(c)
    else: groups.append([c])
print(f"{W}x{H} px at {dpi} dpi ({ppp:.2f} px per pt); {len(groups)} full-height rules")
bad = 0
for g in groups:
    lo, hi = g[0], g[-1]
    win = int(3 * ppp)
    L = dark[:, lo - win:lo][:, ::-1]            # leftwards from the rule
    R = dark[:, hi + 1:hi + 1 + win]
    dl = np.where(L.any(axis=1), L.argmax(axis=1), win) / ppp
    dr = np.where(R.any(axis=1), R.argmax(axis=1), win) / ppp
    nl, nr = int((dl < 0.25).sum()), int((dr < 0.25).sum())
    tl, tr = int((dl == 0).sum()), int((dr == 0).sum())
    bad += (tl + tr) > 0
    print(f"rule x = {lo/ppp:.3f}..{(hi+1)/ppp:.3f} pt ({len(g)/ppp:.3f} pt wide): "
          f"nearest ink left {dl.min():.3f} pt, right {dr.min():.3f} pt; "
          f"rows within 0.25 pt: left {nl}, right {nr}; rows TOUCHING: left {tl}, right {tr} (of {H})")
sys.exit(1 if bad else 0)
