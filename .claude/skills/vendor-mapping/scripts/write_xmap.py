"""Turn mapping.json into an xLights .xmap, and list its targets in a new sequence in drawing order.

  python -I write_xmap.py xmap  <mapping.json> <show folder> <out.xmap>
  python -I write_xmap.py prepare <mapping.json> <show folder> <new empty .xsq>
  python -I write_xmap.py finish  <mapping.json> <show folder> <imported .xsq> <vendor package> [sequence name]

"prepare" lists every target in the empty sequence. The xLights importer silently skips a prop
that is not in the sequence yet, and a new sequence may only hold one view.
"finish" switches singing props to a face they really have, stores the vendor's picture faces in the sequence, and lets a single vendor prop that drives a whole
group draw in full on each prop of it (what "Convert Render Style" does in the import window).

xLights draws lower rows over higher ones: whole-house groups go first, then prop groups, then
single props; whole-house groups the vendor drew over the rest go at the very end. Close the sequence in xLights
before using "prepare".
"""
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from map_vendor import (PARSER, Layout, base, carry_faces, draw_order, etree, fit_render_style, fix_faces,  # noqa: E402
                        unpack)


def main():
    sys.stdout.reconfigure(errors='replace')
    mode, mj, show, out = sys.argv[1:5]
    with open(mj, encoding='utf-8') as f:
        rows = json.load(f)['rows']
    lay = Layout(os.path.join(show, 'xlights_rgbeffects.xml'))
    names = draw_order(rows, lay)
    if mode == 'xmap':
        place = {n: i for i, n in enumerate(names)}
        items = []
        for r in rows:
            m = base(r['target'], lay)
            s = r['target'][len(m) + 1:]
            items.append((place[m], m, 'Strand 1' if s == 'Strand' else s, re.sub(r'/Strand$', '/Strand 1', r['source'])))
        items.sort()
        with open(out, 'w', encoding='utf-8', newline='\n') as f:
            f.write('false\n%d\n' % len(names) + ''.join(n + '\n' for n in names))
            f.writelines('%s\t%s\t\t%s\twhite\n' % i[1:] for i in items)
        print('%d rows on %d props and groups -> %s' % (len(items), len(names), out))
        return
    if mode == 'finish' and len(sys.argv) < 6:
        sys.exit('finish also needs the vendor package')
    tree = etree.parse(out, PARSER)
    root = tree.getroot()
    if mode == 'finish':
        print('%d Faces effects switched to a face the prop has' % fix_faces(root, lay))
        with tempfile.TemporaryDirectory() as tmp:
            kept, short = carry_faces(root, lay, unpack(sys.argv[5], tmp, (sys.argv[6:] or [None])[0])[1], sys.argv[5])
        print('%d picture faces stored in the sequence' % kept)
        if short:
            print('   pictures missing from the package for: ' + ', '.join(short))
        print('%d effects set to draw in full on each prop of a group' % fit_render_style(
            root, {r['target'] for r in rows if r.get('spread')}))
    elif mode == 'prepare':
        if any(e.get('type') != 'timing' and e.find('.//Effect') is not None for e in root.find('ElementEffects')):
            sys.exit('this sequence already has effects; prepare needs an empty one')
        for tag in ('DisplayElements', 'ElementEffects'):
            box = root.find(tag)
            box[:] = [e for e in box if e.get('type') == 'timing']
            for n in names:
                e = etree.SubElement(box, 'Element', type='model', name=n)
                if tag == 'DisplayElements':
                    for k, v in (('collapsed', '0'), ('visible', '1'), ('active', '1')):
                        e.set(k, v)
                else:
                    etree.SubElement(e, 'EffectLayer')
        print('%d props and groups listed in %s' % (len(names), out))
    else:
        sys.exit('unknown mode: ' + mode)
    tree.write(out, encoding='UTF-8', xml_declaration=True)


if __name__ == '__main__':
    main()
