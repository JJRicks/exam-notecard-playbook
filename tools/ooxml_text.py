#!/usr/bin/env python3
"""Dump the text of a .docx or .pptx in reading order, with OMML math linearized
and pictures named.  Standard library only.

    python3 ooxml_text.py file.docx > out.txt
    python3 ooxml_text.py file.pptx > out.txt
"""
import sys, zipfile, re, posixpath
import xml.etree.ElementTree as ET

NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'mc': 'http://schemas.openxmlformats.org/markup-compatibility/2006',
    'v': 'urn:schemas-microsoft-com:vml',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
    'a14': 'http://schemas.microsoft.com/office/drawing/2010/main',
    'rel': 'http://schemas.openxmlformats.org/package/2006/relationships',
}
def q(tag):
    pre, name = tag.split(':')
    return '{%s}%s' % (NS[pre], name)
def local(el):
    return el.tag.split('}')[-1]
def nsof(el):
    return el.tag.split('}')[0].strip('{')

M = NS['m']; W = NS['w']; A = NS['a']; P = NS['p']

# ---------------------------------------------------------------- OMML
def mchild(el, name):
    return el.find('{%s}%s' % (M, name))
def mval(el, path):
    cur = el
    for name in path:
        if cur is None: return None
        cur = mchild(cur, name)
    if cur is None: return None
    return cur.get('{%s}val' % M)

def needs_paren(s):
    s = s.strip()
    if re.fullmatch(r'[\w.Ͱ-Ͽ′°]+', s): return False
    if s.startswith('(') and s.endswith(')'):
        depth = 0
        for i, ch in enumerate(s):
            if ch == '(': depth += 1
            elif ch == ')':
                depth -= 1
                if depth == 0 and i != len(s) - 1: return True
        return False
    return True
def par(s):
    return '(%s)' % s if needs_paren(s) else s

def omml(el):
    """Linearize an OMML element (or a container of them)."""
    if nsof(el) != M:
        # a w:r inside math, or anything foreign: take its text
        return ''.join(omml(c) for c in el)
    t = local(el)
    if t == 't': return el.text or ''
    if t == 'r': return ''.join(omml(c) for c in el if local(c) == 't')
    if t in ('rPr', 'ctrlPr', 'fPr', 'sSubPr', 'sSupPr', 'sSubSupPr', 'radPr', 'dPr', 'naryPr',
             'funcPr', 'accPr', 'barPr', 'limLowPr', 'limUppPr', 'eqArrPr', 'mPr', 'boxPr',
             'groupChrPr', 'sPrePr', 'borderBoxPr', 'oMathParaPr', 'argPr', 'mcs', 'mrPr'):
        return ''
    sub = lambda name: omml(mchild(el, name)) if mchild(el, name) is not None else ''
    if t == 'f':
        typ = mval(el, ['fPr', 'type'])
        n, d = sub('num'), sub('den')
        if typ == 'noBar': return '{%s over %s}' % (n, d)
        return '%s/%s' % (par(n), par(d))
    if t == 'sSub': return '%s_%s' % (par(sub('e')) if len(sub('e')) > 6 else sub('e'), brace(sub('sub')))
    if t == 'sSup': return '%s^%s' % (par(sub('e')) if needs_paren(sub('e')) else sub('e'), brace(sub('sup')))
    if t == 'sSubSup': return '%s_%s^%s' % (sub('e'), brace(sub('sub')), brace(sub('sup')))
    if t == 'sPre': return '_%s^%s %s' % (brace(sub('sub')), brace(sub('sup')), sub('e'))
    if t == 'rad':
        deg = sub('deg')
        hide = mval(el, ['radPr', 'degHide'])
        if deg and hide not in ('1', 'on', 'true'): return 'root[%s](%s)' % (deg, sub('e'))
        return 'sqrt(%s)' % sub('e')
    if t == 'd':
        beg = mval(el, ['dPr', 'begChr']); end = mval(el, ['dPr', 'endChr']); sep = mval(el, ['dPr', 'sepChr'])
        if beg is None: beg = '('
        if end is None: end = ')'
        if sep is None: sep = '|'
        parts = [omml(c) for c in el if local(c) == 'e']
        return beg + sep.join(parts) + end
    if t == 'nary':
        ch = mval(el, ['naryPr', 'chr']) or '∫'
        lo, hi = sub('sub'), sub('sup')
        s = ch
        if lo: s += '_' + brace(lo)
        if hi: s += '^' + brace(hi)
        return s + ' ' + sub('e')
    if t == 'func': return '%s(%s)' % (sub('fName'), sub('e')) if needs_paren(sub('e')) else '%s %s' % (sub('fName'), sub('e'))
    if t == 'acc':
        ch = mval(el, ['accPr', 'chr']) or '̂'
        names = {'̂': 'hat', '̄': 'bar', '¯': 'bar', '⃗': 'vec', '̇': 'dot', '̃': 'tilde'}
        return '%s(%s)' % (names.get(ch, 'acc' + ch), sub('e'))
    if t == 'bar': return 'bar(%s)' % sub('e')
    if t == 'limLow': return '%s_{%s}' % (sub('e'), sub('lim'))
    if t == 'limUpp': return '%s^{%s}' % (sub('e'), sub('lim'))
    if t == 'eqArr': return '{ ' + ' ;; '.join(omml(c) for c in el if local(c) == 'e') + ' }'
    if t == 'm':
        rows = []
        for mr in el:
            if local(mr) == 'mr': rows.append(' & '.join(omml(c) for c in mr if local(c) == 'e'))
        return '[ ' + ' ;; '.join(rows) + ' ]'
    if t == 'groupChr': return sub('e')
    if t in ('box', 'borderBox', 'phant'): return sub('e')
    # containers: oMath, oMathPara, e, num, den, sub, sup, deg, fName, lim ...
    return ''.join(omml(c) for c in el)

def brace(s):
    return s if re.fullmatch(r'[\wͰ-Ͽ]{1,1}', s or '') else '{%s}' % s

# ---------------------------------------------------------------- relationships
def load_rels(z, part):
    d, f = posixpath.split(part)
    relp = posixpath.join(d, '_rels', f + '.rels')
    out = {}
    if relp in z.namelist():
        root = ET.fromstring(z.read(relp))
        for r in root:
            out[r.get('Id')] = (r.get('Target'), r.get('Type', '').split('/')[-1])
    return out

# ---------------------------------------------------------------- DOCX
def docx_runs(el, rels, out):
    """Collect text of a paragraph-level container into list out."""
    for c in el:
        ns, t = nsof(c), local(c)
        if ns == M and t in ('oMath', 'oMathPara'):
            out.append(' ⟦' + omml(c).strip() + '⟧ ')
        elif ns == W and t == 'r':
            for g in c:
                gt = local(g)
                if nsof(g) == W and gt == 't': out.append(g.text or '')
                elif gt == 'tab': out.append('\t')
                elif gt in ('br', 'cr'): out.append('\n')
                elif gt == 'sym': out.append('[sym %s]' % g.get(q('w:char')))
                elif gt in ('drawing', 'pict', 'object'):
                    out.append(pics(g, rels))
                    for tb in g.iter(q('w:txbxContent')):
                        out.append('\n[textbox: ' + docx_block_text(tb, rels) + ']\n')
                elif gt == 'AlternateContent':
                    ch = g.find(q('mc:Choice'))
                    tgt = ch if ch is not None else g.find(q('mc:Fallback'))
                    if tgt is not None:
                        out.append(pics(tgt, rels))
                        seen = False
                        for tb in tgt.iter(q('w:txbxContent')):
                            out.append('\n[textbox: ' + docx_block_text(tb, rels) + ']\n'); seen = True
                elif nsof(g) == M:
                    out.append(omml(g))
        elif ns == W and t in ('hyperlink', 'smartTag', 'sdt', 'sdtContent', 'ins', 'fldSimple'):
            docx_runs(c, rels, out)
        elif t == 'AlternateContent':
            ch = c.find(q('mc:Choice'))
            if ch is not None: docx_runs(ch, rels, out)

def pics(el, rels):
    s = ''
    for b in el.iter(q('a:blip')):
        rid = b.get(q('r:embed')) or b.get(q('r:link'))
        s += ' [IMG %s] ' % (rels.get(rid, ('?',))[0])
    for b in el.iter(q('v:imagedata')):
        rid = b.get(q('r:id'))
        s += ' [IMG %s] ' % (rels.get(rid, ('?',))[0])
    return s

def docx_block_text(container, rels, depth=0):
    lines = []
    for c in container:
        t = local(c)
        if nsof(c) == W and t == 'p':
            out = []
            ppr = c.find(q('w:pPr'))
            prefix = ''
            if ppr is not None:
                st = ppr.find(q('w:pStyle'))
                if st is not None and re.match(r'(?i)heading|title', st.get(q('w:val'), '')):
                    prefix = '## '
                num = ppr.find(q('w:numPr'))
                if num is not None:
                    il = num.find(q('w:ilvl'))
                    lvl = int(il.get(q('w:val'))) if il is not None else 0
                    prefix = '  ' * lvl + '- '
            docx_runs(c, rels, out)
            txt = ''.join(out)
            if txt.strip(): lines.append(prefix + txt)
        elif nsof(c) == W and t == 'tbl':
            for tr in c.iter(q('w:tr')):
                cells = []
                for tc in tr.findall(q('w:tc')):
                    cells.append(docx_block_text(tc, rels, depth + 1).replace('\n', ' // '))
                lines.append('| ' + ' | '.join(cells) + ' |')
        elif t in ('sdt',):
            sc = c.find(q('w:sdtContent'))
            if sc is not None: lines.append(docx_block_text(sc, rels, depth))
    return '\n'.join(lines)

def dump_docx(path):
    z = zipfile.ZipFile(path)
    rels = load_rels(z, 'word/document.xml')
    root = ET.fromstring(z.read('word/document.xml'))
    body = root.find(q('w:body'))
    print(docx_block_text(body, rels))

# ---------------------------------------------------------------- PPTX
def a_text(txbody):
    paras = []
    for p in txbody.findall(q('a:p')):
        out = []
        lvl = 0
        ppr = p.find(q('a:pPr'))
        if ppr is not None and ppr.get('lvl'): lvl = int(ppr.get('lvl'))
        for c in p:
            t = local(c)
            if t in ('r', 'fld'):
                tt = c.find(q('a:t'))
                if tt is not None and tt.text: out.append(tt.text)
            elif t == 'br': out.append(' / ')
            elif t == 'm' or nsof(c) == M:
                out.append(' ⟦' + omml(c).strip() + '⟧ ')
            elif t == 'AlternateContent':
                ch = c.find(q('mc:Choice'))
                if ch is not None:
                    for mm in ch.iter('{%s}oMath' % M):
                        out.append(' ⟦' + omml(mm).strip() + '⟧ ')
        s = ''.join(out)
        if s.strip(): paras.append('  ' * lvl + s)
    return paras

def shape_pos(el):
    off = None
    for xf in el.iter(q('a:off')):
        off = xf; break
    ext = None
    for xf in el.iter(q('a:ext')):
        if xf.get('cx'): ext = xf; break
    x = int(off.get('x')) if off is not None else 0
    y = int(off.get('y')) if off is not None else 0
    cx = int(ext.get('cx')) if ext is not None else 0
    cy = int(ext.get('cy')) if ext is not None else 0
    return x, y, cx, cy

def walk_shapes(tree, rels, items, dx=0, dy=0):
    for el in tree:
        t = local(el)
        if t == 'AlternateContent':
            ch = el.find(q('mc:Choice'))
            fb = el.find(q('mc:Fallback'))
            # prefer the Choice (it holds real math); fall back to picture
            tgt = ch if ch is not None else fb
            if tgt is not None: walk_shapes(tgt, rels, items, dx, dy)
            continue
        if t == 'grpSp':
            walk_shapes(el, rels, items, dx, dy); continue
        if t in ('sp', 'cxnSp'):
            x, y, cx, cy = shape_pos(el)
            tb = el.find(q('p:txBody'))
            name = ''
            nv = el.find(q('p:nvSpPr'))
            if nv is not None:
                cn = nv.find(q('p:cNvPr'))
                if cn is not None: name = cn.get('name', '')
            if tb is not None:
                paras = a_text(tb)
                if paras: items.append((y, x, 'TEXT', name, paras, (cx, cy)))
        elif t == 'pic':
            x, y, cx, cy = shape_pos(el)
            blip = None
            for b in el.iter(q('a:blip')): blip = b; break
            tgt = rels.get(blip.get(q('r:embed')), ('?',))[0] if blip is not None else '?'
            crop = el.find('.//' + q('a:srcRect'))
            cr = ''
            if crop is not None and crop.attrib: cr = ' crop=%s' % dict(crop.attrib)
            items.append((y, x, 'IMG', tgt + cr, [], (cx, cy)))
        elif t == 'graphicFrame':
            x, y, cx, cy = shape_pos(el)
            rows = []
            for tr in el.iter(q('a:tr')):
                cells = []
                for tc in tr.findall(q('a:tc')):
                    tb = tc.find(q('a:txBody'))
                    cells.append(' // '.join(a_text(tb)) if tb is not None else '')
                rows.append('| ' + ' | '.join(cells) + ' |')
            if rows: items.append((y, x, 'TABLE', '', rows, (cx, cy)))
            else: items.append((y, x, 'GRAPHIC', ET.tostring(el, encoding='unicode')[:200], [], (cx, cy)))

def dump_pptx(path):
    z = zipfile.ZipFile(path)
    names = [n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)]
    # presentation order
    pres = ET.fromstring(z.read('ppt/presentation.xml'))
    prels = load_rels(z, 'ppt/presentation.xml')
    order = []
    for sid in pres.iter(q('p:sldId')):
        rid = sid.get(q('r:id'))
        order.append(posixpath.normpath(posixpath.join('ppt', prels[rid][0])))
    for i, n in enumerate(order, 1):
        rels = load_rels(z, n)
        root = ET.fromstring(z.read(n))
        tree = root.find(q('p:cSld')).find(q('p:spTree'))
        items = []
        walk_shapes(tree, rels, items)
        items.sort(key=lambda it: (it[0] // 300000, it[1]))
        hidden = root.get('show') == '0'
        print('\n' + '=' * 30 + ' SLIDE %d (%s)%s' % (i, posixpath.basename(n), '  [HIDDEN]' if hidden else ''))
        for y, x, kind, name, paras, (cx, cy) in items:
            pos = '@(%.1f,%.1f %.1fx%.1f in)' % (x / 914400, y / 914400, cx / 914400, cy / 914400)
            if kind == 'TEXT':
                print('[%s] %s' % (name, pos))
                for p_ in paras: print('   ' + p_)
            elif kind == 'IMG':
                print('[IMG %s] %s' % (name, pos))
            else:
                print('[%s] %s' % (kind, pos))
                for p_ in paras: print('   ' + p_)
        # notes
        for rid, (tgt, typ) in rels.items():
            if typ == 'notesSlide':
                np_ = posixpath.normpath(posixpath.join(posixpath.dirname(n), tgt))
                nroot = ET.fromstring(z.read(np_))
                txt = []
                for tb in nroot.iter(q('p:txBody')):
                    txt += a_text(tb)
                txt = [t_ for t_ in txt if not re.fullmatch(r'\s*\d+\s*', t_)]
                if txt:
                    print('[NOTES]')
                    for t_ in txt: print('   ' + t_)

if __name__ == '__main__':
    p = sys.argv[1]
    if p.lower().endswith('.docx'): dump_docx(p)
    elif p.lower().endswith('.pptx'): dump_pptx(p)
    else: sys.exit('docx or pptx only')
