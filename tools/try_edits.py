"""Try text edits on a solid-layout notecard without touching it, and report the fit.

On a full card a 20-character addition in the middle of a section can add a whole line (the
paragraph is re-broken) or none at all, and the last-line fill that short_lines.py prints does
not tell which. So: put the edits in a file, try them, and apply only a combination that was
tried.

An edits file is Python that defines  R = [(old, new), ...].  Every `old` must occur exactly
once in the card source (raw triple-quoted strings keep the TeX readable).

Usage: python3 try_edits.py card.tex edits1.py [edits2.py ...] [--apply]
  without --apply: builds a scratch copy and prints pages, lines over, column 4, short lines
  with --apply:    the same, then writes the card only if the result is one page with no
                   overfull boxes and no missing characters
"""
import os
import re
import runpy
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
card, edit_files = args[0], args[1:]
src = open(card, encoding='utf-8').read()
changed = 0
for f in edit_files:
    for old, new in runpy.run_path(f)['R']:
        if src.count(old) != 1:
            sys.exit(f'{f}: anchor found {src.count(old)} times, need exactly 1: {old[:70]!r}')
        src = src.replace(old, new)
        changed += len(new) - len(old)
size = float(re.search(r'\\newcommand\\bodysize\{([0-9.]+)\}', src).group(1))
lines = int(re.search(r'\\newcommand\\nlines\{([0-9]+)\}', src).group(1))
pitch = f'{(360 - size) / (lines - 1):.4f}'
with tempfile.TemporaryDirectory() as tmp:
    open(os.path.join(tmp, 't.tex'), 'w', encoding='utf-8').write(src)
    run = subprocess.run(['tectonic', '-X', 'compile', '--keep-logs', 't.tex'], cwd=tmp, capture_output=True, text=True)
    if run.returncode:
        sys.exit(run.stderr[-1500:])
    log = open(os.path.join(tmp, 't.log'), errors='replace').read()
    pdf = os.path.join(tmp, 't.pdf')
    stats = subprocess.run([sys.executable, os.path.join(here, 'solid_stats.py'), pdf, f'--pitch={pitch}', '--columns'],
                           capture_output=True, text=True).stdout
    short = subprocess.run([sys.executable, os.path.join(here, 'short_lines.py'), pdf, f'--pitch={pitch}'],
                           capture_output=True, text=True).stdout
overfull, missing = log.count('Overfull'), log.count('Missing character')
print(f'source changed by {changed} characters; overfull boxes {overfull}; missing characters {missing}')
print(stats.strip())
print(short.strip())
one_page = 'pages: 1 ' in stats
if '--apply' in sys.argv:
    if one_page and not overfull and not missing:
        open(card, 'w', encoding='utf-8').write(src)
        print('APPLIED to', card)
    else:
        sys.exit('NOT applied: the result is not one clean page')
