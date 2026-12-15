"""Edit cell values in an unzipped .xlsx (raw XML) preserving everything else.
Usage: python xlsx_edit.py <unzipped_dir> <edits.json> <out.xlsx>
edits.json: {"sheet1.xml": {"B2": "texto", "E3": 792.0, "H3": "=E3-F3", "H10": null}, ...}
  str starting with '=' -> formula; str -> inline string; number -> number; null -> clear value (keep style)
"""
import sys, re, json, os, zipfile
from xml.sax.saxutils import escape

def col2n(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n

def split_ref(r):
    m = re.match(r'([A-Z]+)(\d+)$', r)
    return m.group(1), int(m.group(2))

def build_cell(ref, style, val):
    s = f' s="{style}"' if style else ''
    if val is None:
        return f'<c r="{ref}"{s}/>'
    if isinstance(val, str) and val.startswith('='):
        return f'<c r="{ref}"{s}><f>{escape(val[1:])}</f></c>'
    if isinstance(val, str):
        return f'<c r="{ref}"{s} t="inlineStr"><is><t xml:space="preserve">{escape(val)}</t></is></c>'
    return f'<c r="{ref}"{s}><v>{repr(float(val)) if not float(val).is_integer() else int(val)}</v></c>'

cell_re = lambda ref: re.compile(r'<c r="%s"(?P<attrs>[^>]*?)(?:/>|>(?P<body>.*?)</c>)' % ref, re.S)

def set_cell(xml, ref, val):
    col, row = split_ref(ref)
    m = cell_re(ref).search(xml)
    if m:
        sm = re.search(r'\ss="(\d+)"', m.group('attrs'))
        style = sm.group(1) if sm else None
        return xml[:m.start()] + build_cell(ref, style, val) + xml[m.end():]
    # insert into row
    rm = re.search(r'<row r="%d"[^>]*?(?:/>|>(.*?)</row>)' % row, xml, re.S)
    newc = build_cell(ref, None, val)
    if rm:
        if rm.group(0).endswith('/>'):
            rowtag = rm.group(0)[:-2] + '>' + newc + '</row>'
            return xml[:rm.start()] + rowtag + xml[rm.end():]
        body = rm.group(1)
        # find insertion point by column order
        cells = list(re.finditer(r'<c r="([A-Z]+)%d"' % row, body))
        pos = len(body)
        for c in cells:
            if col2n(c.group(1)) > col2n(col):
                pos = c.start(); break
        body2 = body[:pos] + newc + body[pos:]
        start = rm.start(1)
        return xml[:start] + body2 + xml[rm.end(1):]
    # insert new row in order
    rows = list(re.finditer(r'<row r="(\d+)"', xml))
    ins = None
    for r_ in rows:
        if int(r_.group(1)) > row:
            ins = r_.start(); break
    newrow = f'<row r="{row}">{newc}</row>'
    if ins is None:
        ins = xml.index('</sheetData>')
    return xml[:ins] + newrow + xml[ins:]

def main():
    src, edits_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    edits = json.load(open(edits_path, encoding='utf-8'))
    for sheet, cells in edits.items():
        p = os.path.join(src, 'xl', 'worksheets', sheet)
        xml = open(p, encoding='utf-8').read()
        for ref, val in cells.items():
            xml = set_cell(xml, ref, val)
        open(p, 'w', encoding='utf-8').write(xml)
    # force recalculation, drop calcChain
    wbp = os.path.join(src, 'xl', 'workbook.xml')
    wb = open(wbp, encoding='utf-8').read()
    wb = re.sub(r'<calcPr([^/]*)/>', lambda m: '<calcPr' + re.sub(r'\sfullCalcOnLoad="\d"', '', m.group(1)) + ' fullCalcOnLoad="1"/>', wb)
    open(wbp, 'w', encoding='utf-8').write(wb)
    cc = os.path.join(src, 'xl', 'calcChain.xml')
    if os.path.exists(cc):
        os.remove(cc)
        rp = os.path.join(src, 'xl', '_rels', 'workbook.xml.rels')
        r = open(rp, encoding='utf-8').read()
        r = re.sub(r'<Relationship [^>]*calcChain[^>]*/>', '', r)
        open(rp, 'w', encoding='utf-8').write(r)
        ct = os.path.join(src, '[Content_Types].xml')
        c = open(ct, encoding='utf-8').read()
        c = re.sub(r'<Override [^>]*calcChain[^>]*/>', '', c)
        open(ct, 'w', encoding='utf-8').write(c)
    # rezip ([Content_Types].xml first)
    files = []
    for root, _, fs in os.walk(src):
        for f in fs:
            full = os.path.join(root, f)
            files.append(os.path.relpath(full, src).replace('\\', '/'))
    files.sort(key=lambda x: (x != '[Content_Types].xml', x))
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(os.path.join(src, f), f)
    print('ok', out)

if __name__ == '__main__':
    main()
