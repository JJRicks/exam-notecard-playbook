"""List the part-filled lines of a solid-layout 6x5 notecard PDF.

Every line of a solid card is justified to the full column width except the last line of each
section (each \\hd starts a new paragraph). This prints those short lines with how full they
are, so a short shortcut or warning can be added to fill them, or a few words trimmed to pull a
nearly empty line back and free a whole line.

Usage: python3 short_lines.py card.pdf --pitch=3.0237 [--below=0.93]
(--pitch is the TeX line pitch that solid_fit.sh / the card's knobs give, in TeX pt)
"""
import collections
import re
import subprocess
import sys

COLUMNS = 4


def short_lines(path, pitch_pdf, below):
    bbox = subprocess.run(['pdftotext', '-f', '1', '-l', '1', '-bbox', path, '-'],
                          capture_output=True, text=True, check=True).stdout
    page = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', bbox)
    colw = float(page.group(1)) / COLUMNS
    pattern = r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>'
    lines = collections.defaultdict(list)          # (column, line number) -> words
    for x0, y0, x1, y1, word in re.findall(pattern, bbox):
        x0, y0, x1, y1 = float(x0), float(y0), float(x1), float(y1)
        col = min(int(x0 / colw), COLUMNS - 1)
        lines[(col, int((y0 + y1) / 2 / pitch_pdf))].append((x0, x1, word))
    out = []
    for (col, n) in sorted(lines):
        words = sorted(lines[(col, n)])
        fill = (max(w[1] for w in words) - col * colw) / colw
        if fill < below:
            out.append((col + 1, n + 1, fill, ' '.join(w[2] for w in words)))
    return out


if __name__ == '__main__':
    below, pitch = 0.93, 3.1289
    for arg in sys.argv[2:]:
        if arg.startswith('--below='):
            below = float(arg.split('=')[1])
        if arg.startswith('--pitch='):
            pitch = float(arg.split('=')[1])
    for col, n, fill, text in short_lines(sys.argv[1], pitch * 72 / 72.27, below):
        print(f'col {col} line {n:3d}  {fill * 100:3.0f}% full  ...{text[-70:]}')
