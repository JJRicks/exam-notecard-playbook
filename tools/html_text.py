#!/usr/bin/env python3
"""Strip an HTML lesson to readable text: drops script/style/svg, keeps headings, lists, tables and
the LaTeX in \( \) or $$.   python3 html_text.py in.html > out.txt"""
import sys, re, html
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
for tag in ('script', 'style', 'svg', 'noscript', 'canvas', 'template'):
    s = re.sub(r'<%s\b.*?</%s\s*>' % (tag, tag), ' ', s, flags=re.S | re.I)
s = re.sub(r'<(h[1-6])\b[^>]*>', lambda m: '\n\n' + '#' * int(m.group(1)[1]) + ' ', s, flags=re.I)
s = re.sub(r'<li\b[^>]*>', '\n- ', s, flags=re.I)
s = re.sub(r'<(td|th)\b[^>]*>', ' | ', s, flags=re.I)
s = re.sub(r'<(br|/p|/div|/tr|/h[1-6]|/li|/section|/details|/summary|/table|/ul|/ol|/figure|/figcaption|/button|/label)\b[^>]*>', '\n', s, flags=re.I)
s = re.sub(r'<(summary|button|label)\b[^>]*>', '\n[', s, flags=re.I)
s = re.sub(r'<[^>]+>', '', s)
s = html.unescape(s)
s = re.sub(r'[ \t\r\f\v]+', ' ', s)
s = re.sub(r' *\n *', '\n', s)
s = re.sub(r'\n{3,}', '\n\n', s)
print(s.strip())
