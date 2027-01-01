"""Map a vendor sequence onto the vendor's own layout: every prop should come back as itself.

  python -I self_test.py <vendor .zip/.xsqz> [...]
"""
import json
import os
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
for pkg in sys.argv[1:]:
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(pkg) as z:
            n = [i for i in z.namelist() if os.path.basename(i).lower() == 'xlights_rgbeffects.xml' and '__MACOSX' not in i]
            if not n:
                print('SKIP, no layout inside:', os.path.basename(pkg))
                continue
            lay = os.path.join(tmp, 'xlights_rgbeffects.xml')
            with open(lay, 'wb') as f:
                f.write(z.read(n[0]))
        p = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'map_vendor.py'), pkg, lay, '--out', tmp],
                           capture_output=True, text=True, encoding='utf-8')
        if p.returncode:
            print('FAIL', os.path.basename(pkg), p.stderr[-600:])
            continue
        with open(os.path.join(tmp, 'mapping.json'), encoding='utf-8') as f:
            m = json.load(f)
        good = sum(r['effects'] for r in m['rows'] if r['target'] == r['source'])
        seq = {r['source'] for r in m['rows']} | {u['source'] for u in m['coverage']['unmapped']}
        wrong = [r for r in m['rows'] if r['target'] != r['source'] and r['target'] in seq]
        print('%-60s %3.0f%% of effects on their own prop, %d mismatched' % (
            os.path.basename(pkg)[:60], 100 * good / m['coverage']['effects'], len(wrong)))
        for r in wrong[:12]:
            print('    %s <- %s' % (r['target'], r['source']))
        for u in m['coverage']['unmapped'][:5]:
            print('    unmapped: %s (%d)' % (u['source'], u['effects']))
