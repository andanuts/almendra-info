# Convierte un artículo pegado desde Blogger (texto plano con enlaces [t](u)) en HTML.
# Uso: text2post.py fuente.txt salida.md --id X --title ... (frontmatter pasado por JSON)
import re, sys, json, html
src, out, meta = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
H2, H3, LIST_BLOCKS, RENAME = set(meta.get('h2', [])), set(meta.get('h3', [])), meta.get('lists', []), meta.get('rename', {})
lines = open(src, encoding='utf-8').read().split('\n')[1:]  # primera línea = título
def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
outp, i, in_sources = [], 0, False
for a, b in meta.get('replace', {}).items():
    lines = [x.replace(a, b) for x in lines]
lines = [l.rstrip() for l in lines]
while i < len(lines):
    l = lines[i].strip()
    if not l: i += 1; continue
    if l in RENAME: l = RENAME[l]
    if l == 'Fuentes y referencias':
        outp.append('<hr>\n<h3>Fuentes y referencias</h3>\n<ul>'); in_sources = True; i += 1; continue
    if in_sources:
        if l.startswith('Redacción'): outp.append('</ul>'); outp.append(f'<p><i>{inline(l)}</i></p>'); in_sources = False
        else: outp.append(f'<li>{inline(l)}</li>')
        i += 1; continue
    if l in H2 or lines[i].strip() in H2:
        outp.append(f'<h2>{inline(l)}</h2>'); i += 1; continue
    if l in H3:
        outp.append(f'<h3>{inline(l)}</h3>'); i += 1; continue
    if '\t' in l:  # tabla
        rows = []
        while i < len(lines) and '\t' in lines[i]: rows.append(lines[i].split('\t')); i += 1
        t = ['<table>', '<tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr>']
        t += ['<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]]
        outp.append('\n'.join(t + ['</table>'])); continue
    if any(l.startswith(p) for p in LIST_BLOCKS):
        items = []
        while i < len(lines) and lines[i].strip() and any(lines[i].strip().startswith(p) for p in LIST_BLOCKS):
            it = inline(lines[i].strip())
            it = re.sub(r'^([^:.]{3,90}[:.])\s', r'<b>\1</b> ', it, count=1) if meta.get('boldlead') else it
            items.append(f'<li>{it}</li>'); i += 1
        outp.append('<ul>\n' + '\n'.join(items) + '\n</ul>'); continue
    outp.append(f'<p>{inline(l)}</p>'); i += 1
fm = meta['fm']
head = ['---'] + [f'{k}: {json.dumps(v, ensure_ascii=False) if isinstance(v,(list,str)) and k in ("title","description","tags") else v}' for k, v in fm.items()] + ['---', '']
open(out, 'w', encoding='utf-8').write('\n'.join(head) + '\n'.join(outp) + '\n')
print('ok', len(outp), 'blocks')
