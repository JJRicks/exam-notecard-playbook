"""Word-level diff of two card sources (body only). Usage: srcdiff.py old.tex new.tex [--brief]"""
import sys, difflib
def body(p):
    s = open(p, encoding='utf-8').read()
    return s[s.index(r'\begin{multicols*}'):].split()
a, b = body(sys.argv[1]), body(sys.argv[2])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = dele = ins = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1; dele += i2 - i1; ins += j2 - j1
    if '--brief' not in sys.argv:
        print(f'[{n}] ...{" ".join(a[max(0,i1-5):i1])}\n    OLD: {" ".join(a[i1:i2])}\n    NEW: {" ".join(b[j1:j2])}\n    ...{" ".join(a[i2:i2+5])}')
print('hunks:', n, ' words removed', dele, ' words added', ins)
