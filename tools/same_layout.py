"""Check that two PDFs put the same words at the same places (pdftotext -bbox, within 0.05 pt).

Used to confirm that the red/blue copy made by parity_tex.py has the card's own line breaks.
Usage: python3 same_layout.py a.pdf b.pdf      (exit status 1 if any word has moved)
"""
import collections
import re
import subprocess
import sys

TOL = 0.05


def words(path):
    text = subprocess.run(['pdftotext', '-bbox', path, '-'], capture_output=True, text=True, check=True).stdout
    found = collections.defaultdict(list)
    pattern = r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="[\d.]+">(.*?)</word>'
    for x, y, word in re.findall(pattern, text):
        found[word].append((float(x), float(y)))
    return found


a, b = words(sys.argv[1]), words(sys.argv[2])
moved = []
for word, places in a.items():
    others = list(b.get(word, []))
    for x, y in places:
        hit = next((p for p in others if abs(p[0] - x) <= TOL and abs(p[1] - y) <= TOL), None)
        if hit is None:
            moved.append((word, x, y))
        else:
            others.remove(hit)
total_a, total_b = sum(map(len, a.values())), sum(map(len, b.values()))
print(f'{total_a} and {total_b} words; {len(moved)} of the first file have no partner within {TOL} pt in the second')
for word, x, y in moved[:8]:
    print(f'  moved or missing: {word!r} at ({x:.2f}, {y:.2f})')
sys.exit(1 if moved or total_a != total_b else 0)
