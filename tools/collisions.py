"""Find places where ink of one text line touches or nearly touches ink of the next.

Input: a PNG render (pdftoppm -r 1200 -png) of a card built from parity_tex.py's output, in which
alternate lines are red and blue. A site is a cluster of pixels where red ink lies within GAP
pixels of blue ink. GAP 0 = touching or overlapping.

Usage: python3 collisions.py page.png [--dpi=1200] [--sheet=out.png] [--gap=1] [--max=60]
Prints the number of sites for gaps 0..3 px, and writes a contact sheet of the sites at --gap.
"""
import sys
import cv2
import numpy as np

png = sys.argv[1]
dpi, sheet, gap_show, nmax = 1200, None, 1, 60
for a in sys.argv[2:]:
    if a.startswith('--dpi='): dpi = int(a.split('=')[1])
    if a.startswith('--sheet='): sheet = a.split('=', 1)[1]
    if a.startswith('--gap='): gap_show = int(a.split('=')[1])
    if a.startswith('--max='): nmax = int(a.split('=')[1])
img = cv2.imread(png)
B, G, R = (img[..., i].astype(np.int16) for i in range(3))
red = ((R > 150) & (G < 140) & (B < 140)).astype(np.uint8)
blue = ((B > 150) & (G < 140) & (R < 140)).astype(np.uint8)
h, w = red.shape
print(f'{png}: {w}x{h}px, red ink {int(red.sum())} px, blue ink {int(blue.sum())} px')


def sites(gap):
    k = np.ones((2 * gap + 3, 2 * gap + 3), np.uint8)
    hit = cv2.dilate(red, k) & blue
    hit = cv2.dilate(hit, np.ones((25, 25), np.uint8))          # merge hits that belong to one place
    n, _, stats, cent = cv2.connectedComponentsWithStats(hit, 8)
    return [(int(cent[i][0]), int(cent[i][1]), int(stats[i][cv2.CC_STAT_AREA])) for i in range(1, n)]


found = {}
for gap in (0, 1, 2, 3):
    found[gap] = sites(gap)
    print(f'gap <= {gap} px ({gap * 25400 / dpi:.0f} um): {len(found[gap])} sites')
colw = w / 4
for x, y, area in sorted(found[gap_show], key=lambda s: (int(s[0] / colw), s[1]))[:400]:
    print(f'  col {int(x / colw) + 1}  y={y * 72 / dpi:6.1f}pt  x={x * 72 / dpi:6.1f}pt')
if sheet and found[gap_show]:
    tiles = []
    for x, y, area in sorted(found[gap_show], key=lambda s: (int(s[0] / colw), s[1]))[:nmax]:
        x0, y0 = max(0, min(w - 300, x - 150)), max(0, min(h - 180, y - 90))
        t = img[y0:y0 + 180, x0:x0 + 300]
        t = cv2.resize(t, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)
        t = cv2.copyMakeBorder(t, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(0, 0, 0))
        tiles.append(t)
    per = 5
    while len(tiles) % per:
        tiles.append(np.full_like(tiles[0], 255))
    rows = [cv2.hconcat(tiles[i:i + per]) for i in range(0, len(tiles), per)]
    cv2.imwrite(sheet, cv2.vconcat(rows))
    print('sheet:', sheet, f'({len(rows)} rows)')
