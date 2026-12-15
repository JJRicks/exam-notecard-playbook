#!/usr/bin/env python3
"""where.py card.pdf card.tex [--pitch=2.8333]: column and line at which each \\hd section starts, and its length in lines."""
import sys,re,subprocess
pdf,tex=sys.argv[1],sys.argv[2]
pitch=2.8333
for a in sys.argv[3:]:
    if a.startswith('--pitch='): pitch=float(a.split('=')[1])
heads=re.findall(r'\\hd\{([^}]*)\}',open(tex,encoding='utf-8').read())
t=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout
ws=[(float(a),float(b),float(c),float(d),w) for a,b,c,d,w in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<',t)]
nl=int(round((360-3)/pitch))+1
pos=[]
for h in heads:
    toks=h.replace('·',' ').split()
    key=toks[:3]
    found=None
    for i in range(len(ws)-len(key)):
        if all(ws[i+k][4].strip('·')==key[k] for k in range(len(key))):
            x0,y0,x1,y1,_=ws[i]
            col=int(x0//108); line=int(((y0+y1)/2)/pitch)
            if x0-col*108<4: found=(col,line); break
    pos.append((h,found))
tot=[]
for (h,f) in pos:
    if f: tot.append(f[0]*nl+f[1])
    else: tot.append(None)
# end of text
last=max((int(x0//108))*nl+int(((y0+y1)/2)/pitch) for x0,y0,x1,y1,w in ws)
for i,(h,f) in enumerate(pos):
    nxt=tot[i+1] if i+1<len(tot) and tot[i+1] is not None else last+1
    if f: print('col %d line %3d  len %3d  %s'%(f[0]+1,f[1]+1,nxt-tot[i],h[:50]))
    else: print('   ?            %s'%h[:50])
print('text ends at col %d line %d; lines per column %d'%(last//nl+1,last%nl+1,nl))
