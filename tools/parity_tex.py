"""Make a test copy of a solid-layout notecard in which alternate text lines are red and blue.

The copy sets every section in a box, takes the box apart line by line and puts the lines back,
coloured by parity. Line breaks and positions are unchanged (compare `pdftotext -bbox` of the two
builds to confirm). Render the result and run collisions.py on it: wherever red ink touches blue
ink, a glyph of one line touches a glyph of the next.

Usage: python3 parity_tex.py card.tex parity.tex
"""
import sys

PATCH = r'''
% ---------- line-parity colouring (test build only) ----------
\newbox\secbox \newbox\onebox \newcount\lineparity \newif\ifsecopen
\let\origHd\hd
\def\hd#1{\closesec \global\secopentrue \setbox\secbox\vbox\bgroup \origHd{#1}}
\def\closesec{\ifsecopen \par\egroup \global\secopenfalse \emitlines \fi}
\def\emitlines{\ifvoid\secbox\else \emitone \expandafter\emitlines\fi}
\def\emitone{\begingroup \vfuzz=\maxdimen \vbadness=10000
  \setbox2\vsplit\secbox to 0pt
  \setbox2\vbox{\unvbox2 \global\setbox\onebox\lastbox}\endgroup
  \ifvoid\onebox\else \global\advance\lineparity1
    \hbox{\ifodd\lineparity\color[rgb]{1,0,0}\else\color[rgb]{0,0,1}\fi\box\onebox}\fi}
'''

src = open(sys.argv[1], encoding='utf-8').read()
for anchor in (r'\begin{document}', r'\end{multicols*}'):
    assert src.count(anchor) == 1, anchor
src = src.replace(r'\begin{document}', PATCH + r'\begin{document}')
src = src.replace(r'\end{multicols*}', r'\closesec' + '\n' + r'\end{multicols*}')
if r'\vfill' in src:                     # a stamp block follows the text: close the last section before it
    i = src.rindex(r'\vfill')
    src = src[:i] + r'\closesec' + '\n' + src[i:]
open(sys.argv[2], 'w', encoding='utf-8').write(src)
