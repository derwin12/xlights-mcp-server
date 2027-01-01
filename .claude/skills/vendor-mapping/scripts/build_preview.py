"""Import a vendor package with a planned mapping into a new sequence, verify it, and render the house.

  python build_preview.py <vendor.zip> <mapping.json> <show folder> <new sequence name> <preview.mp4>
                          [--audio song.mp3] [--port N] [--sequence NAME]

Stops if xLights is on another show folder, has a sequence open, or the output names already exist.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from map_vendor import PARSER, etree, unpack, usage  # noqa: E402


def answers(port):
    try:
        q = urllib.request.Request('http://127.0.0.1:%s/xlDoAutomation' % port, b'{"cmd": "getShowFolder"}',
                                   {'Content-Type': 'application/json'})
        return b'folder' in urllib.request.urlopen(q, timeout=10).read()
    except OSError:
        return False


def main():
    ap = argparse.ArgumentParser()
    for a in ('package', 'mapping', 'show', 'name', 'video'):
        ap.add_argument(a)
    ap.add_argument('--audio', default='')
    ap.add_argument('--port', help='xLights automation port; found by itself when left out')
    ap.add_argument('--sequence', help='part of the .xsq name, when the package holds several')
    a = ap.parse_args()
    seq = os.path.join(os.path.abspath(a.show), a.name + '.xsq')
    video, mapping, package = map(os.path.abspath, (a.video, a.mapping, a.package))
    for p in (seq, video):
        if os.path.exists(p):
            sys.exit('already exists, use a new name: ' + p)

    if not a.port:
        a.port = next((p for p in ('49913', '49914') if answers(p)), None)
    if not a.port:
        sys.exit('xLights does not answer. Open it on your show folder, then in Preferences allow xFade/automation '
                 '(port A or B), and try again.')

    def xl(cmd, must=True, **kw):
        t = time.time()
        q = urllib.request.Request('http://127.0.0.1:%s/xlDoAutomation' % a.port, json.dumps(dict(kw, cmd=cmd)).encode(),
                                   {'Content-Type': 'application/json'})
        try:
            r = urllib.request.urlopen(q, timeout=3600).read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            r = e.read().decode('utf-8', 'replace')
            if must:
                sys.exit('%s failed: %s' % (cmd, r))
        print('%s %.0fs %s' % (cmd, time.time() - t, r[:700]), flush=True)
        return json.loads(r, strict=False)

    folder = xl('getShowFolder')['folder']
    if os.path.normcase(os.path.abspath(folder)) != os.path.normcase(os.path.abspath(a.show)):
        sys.exit('xLights is on %s' % folder)
    if xl('getOpenSequence', must=False).get('worked') is True:
        sys.exit('a sequence is open in xLights')
    with tempfile.TemporaryDirectory() as tmp:
        head = etree.parse(unpack(package, tmp, a.sequence)[0], PARSER).getroot().find('head')
        secs = math.ceil(float(head.findtext('sequenceDuration')))
        ms = (head.findtext('sequenceTiming') or '25 ms').split()[0]
    tool = [sys.executable, '-I', os.path.join(HERE, 'write_xmap.py')]
    xmap = os.path.join(os.path.dirname(mapping), a.name + '.xmap')
    subprocess.run(tool + ['xmap', mapping, a.show, xmap], check=True)
    xl('newSequence', mediaFile=os.path.abspath(a.audio) if a.audio else '', durationSecs=str(secs), frameMS=ms)
    xl('saveSequence', seq=seq)
    xl('closeSequence', quiet='true', force='false')
    subprocess.run(tool + ['prepare', mapping, a.show, seq], check=True)
    xl('loadSequence', seq=seq, promptIssues='false')
    xl('importXLightsSequence', filename=package, mapmethod='file', mapfile=xmap, importmedia='true')
    xl('saveSequence', seq=seq)
    xl('closeSequence', quiet='true', force='false')
    subprocess.run(tool + ['finish', mapping, a.show, seq, package] + ([a.sequence] if a.sequence else []), check=True)
    xl('loadSequence', seq=seq, promptIssues='false')
    got = usage(seq)[0]
    with open(mapping, encoding='utf-8') as f:
        rows = json.load(f)['rows']
    bad = [(r['target'], r['source'], r['effects'], got[r['target']].n if r['target'] in got else 0) for r in rows]
    bad = [b for b in bad if b[2] != b[3]]
    print('VERIFY %d of %d rows have the planned effect count' % (len(rows) - len(bad), len(rows)))
    for b in bad[:25]:
        print('   %s <- %s: planned %d, got %d' % b)
    xl('renderAll')
    xl('exportVideoPreview', filename=video)
    xl('saveSequence', seq='')
    xl('closeSequence', quiet='true', force='false')


if __name__ == '__main__':
    main()
