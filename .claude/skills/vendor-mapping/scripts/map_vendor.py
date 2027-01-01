"""Plan the best mapping of a vendor xLights sequence onto any layout.

  python -I map_vendor.py <vendor .zip/.xsqz/folder> <show folder or rgbeffects.xml> --out DIR
                          [--overrides overrides.json] [--sequence NAME]

Writes mapping.json (machine readable), mapping.md and mapping.html (report). Never changes a show folder.
No prop of any particular layout is named here: everything comes from the two layouts.
"""
import argparse
import base64
import collections
import hashlib
import html
import json
import math
import os
import re
import sys
import tempfile
import zipfile

try:
    from lxml import etree
except ImportError:
    sys.exit('this needs the lxml package:  %s -m pip install lxml' % sys.executable)

PARSER = etree.XMLParser(resolve_entities=False, huge_tree=True, recover=True)

# ------------------------------------------------------------------ vocabulary
JOB = r'dimmer|intensity|shutter|\bpan\b|\btilt\b|colou?r|gobo|prism|focus|frost|zoom|speed|rotation'
# First hit wins, so specific words come before general ones.
FAMILY = [(f, re.compile(p)) for f, p in [
    ('mover_ctl', r'(\bmh\b|moving ?head|mover).*(' + JOB + ')'),
    ('mover', r'moving ?head|\bmovers?\b|\bmh\b'),
    ('singer', r'sing(ing|er)|chroma ?(character|bulb)|\bface\b'),
    ('treestar', r'tree.*star|star.*tree|mega.*star|\btopper'),
    ('invertedtree', r'(inverted|upside ?down).*tree|tree.*(inverted|upside ?down)'),     # point down: its own kind
    ('megatree', r'mega.*tree'),
    ('spiraltree', r'spiral'),
    ('tree part', r'tree.*(trunk|branch|limb|bark)|(trunk|branch|limb|bark).*tree'),     # a real tree, wrapped
    ('minitree', r'tree'),
    ('icicle', r'icicle'),
    ('snowflake', r'flake|snow ?burst'),
    ('spinner', r'spinner|grand ?illusion|whirl|rosa'),
    ('wreath', r'wreath'),
    ('fan', r'\bfan\b'),
    ('matrix', r'matri(x|ces)|curtain|panel|\btv\b|p5|p10'),
    ('arch', r'\barch(es)?\b'),
    ('cane', r'\bcanes?\b|candy'),
    ('present', r'present|gift|\bcubes?\b'),
    ('stake', r'stakes?\b|peace|forest'),
    ('pole', r'\bpoles?\b'),
    ('flood', r'flood|spot ?light|wash light'),
    ('window', r'window|\bdoors?\b'),
    ('yardline', r'yard|driveway|walkway|side ?walk|\brail(ing)?s?\b|fence|border'),
    ('vertical', r'vert(ical)?s?\b|ver\w{0,2}cals?\b|column'),
    ('roofline', r'roof|eaves?\b|gutter|horizontal|outline'),
    ('sphere', r'sphere|globe|\bball\b'),
    ('star', r'\bstars?\b'),
    ('sign', r'\bsign\b|\bfm\b'),
]]
DISPLAY = {'tree': 'minitree', 'matrix': 'matrix', 'arches': 'arch', 'star': 'star',
           'icicles': 'icicle', 'sphere': 'sphere', 'cube': 'present', 'window frame': 'window',
           'wreath': 'wreath', 'candy canes': 'cane', 'spinner': 'spinner', 'circle': 'spinner'}
# How well one family's effects suit another (symmetric; missing = 0).
_A = """spinner snowflake .65|spinner wreath .7|snowflake wreath .55|spinner fan .6|fan arch .45
fan wreath .5|fan snowflake .5|star snowflake .55|star treestar .85|treestar snowflake .5
star spinner .45|treestar spinner .5|star sphere .4|sphere snowflake .35|sphere spinner .4
sphere flood .4|megatree minitree .45|megatree spiraltree .45|minitree spiraltree .8
pole stake .5|pole vertical .6|pole cane .55|pole megatree .35|stake cane .5|stake arch .35
roofline vertical .6|roofline yardline .65|roofline window .6|roofline icicle .55
vertical window .6|vertical yardline .5|yardline window .45|yardline arch .35
vertical icicle .4|matrix megatree .5|matrix window .25
present sphere .3|present matrix .3|sign matrix .4|sign flood .3|wreath star .4
flood star .3|singer minitree .2|singer sphere .25|singer present .3|singer snowflake .25
singer cane .25|sign star .3|invertedtree megatree .4|invertedtree minitree .35"""
AFF = {}
for _row in _A.replace('\n', '|').split('|'):
    _x, _y, _v = _row.split()
    AFF[_x, _y] = AFF[_y, _x] = float(_v)

PARTS = [(p, re.compile(r)) for p, r in [
    ('spiral', r'spiral|swirl|whirl'),
    ('ring', r'ring|circle|\bband\b|\bhex\b'),
    ('tip', r'\btips?\b|arrow ?head|outt?er ball'),
    ('petal', r'petal|pedal|feather|leaf|leaves|flower|tulip'),
    ('star', r'star'),
    ('spoke', r'spoke|spinner|\barms?\b|arrow|radial|angled'),
    ('bow', r'\bbow'), ('ribbon', r'ribbon|stripe'), ('outline', r'outline|base'),
    ('burst', r'burst|firework|willow|umbrella'), ('arch', r'arch'),
    ('diamond', r'diamond'), ('center', r'cent(er|re)|inner'), ('flake', r'flake')]]
QUALS = {'left': r'\bleft\b|\b\d*l\b', 'right': r'\bright\b|\b\d*r\b', 'odd': r'\bodds?\b',
         'even': r'\bevens?\b', 'top': r'\btops?\b|\bupper\b', 'bottom': r'\bbottoms?\b|\blower\b',
         'inside': r'\binsides?\b', 'outside': r'\boutsides?\b'}
OPPOSITE = {'left': 'right', 'odd': 'even', 'top': 'bottom', 'inside': 'outside'}
OPPOSITE.update({v: k for k, v in list(OPPOSITE.items())})
STOP = set('group grp all the of my in on inch ft no new x a ge efl boscoyo nsr ppd pps'.split())


def norm(s):
    """Lower case, drop a list number such as '18 ' in front, and any punctuation.

    "+" and "&" become "and": "Trees + Stars" is trees with their stars, "Tree Stars" is only the stars.
    """
    s = re.sub(r'([a-z])([A-Z])', r'\1 \2', s).lower()
    s = re.sub(r'^\s*\d+[.)]?\s+', '', s)
    s = re.sub(r'[+&](?! ?\d+ more)', ' and ', s)
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def anyorder(s):
    """Submodel names match in any word order: "Left Speaker" = "Speaker Left"."""
    return ' '.join(sorted(norm(s).split()))


def words(s):
    return {w.rstrip('s') for w in norm(s).split()
            if w not in STOP and not re.fullmatch(r'\d+\w?', w)}


def jac(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def ratio(a, b):
    return min(a, b) / max(a, b) if a > 0 and b > 0 else 0.0


def name_like(a, b):
    """How alike two names are. A combination ("A and B") is never the same thing as a single kind."""
    return jac(words(a), words(b)) * (.5 if ('and' in words(a)) != ('and' in words(b)) else 1)


# model types whose shape tells the prop better than a word in its name
SHAPED = {'sphere': 'sphere', 'arches': 'arch', 'candy canes': 'cane', 'circle': 'wreath'}


def spread(i, n, k):
    """Which of k vendor props (left to right) the i-th of n layout props takes: first to last, none left out at the
    ends (5 bulbs from 8 floods take 1, 3, 5, 6, 8)."""
    return round(i * (k - 1) / (n - 1)) if n > 1 else (k - 1) // 2


def after_matrix(name):
    """The words after the last "matrix" in a name ("Matrix L Candy Cane" -> "l candy cane")."""
    return re.split(r'matri(?:x|ces)', norm(name))[-1]


def family(text):
    """The prop type a name points to; None for a combination of different types."""
    t = re.sub(r'[+&](?! ?\d+ more)', ' and ', re.sub(r'([a-z])([A-Z])', r'\1 \2', text).lower())
    t = re.sub(r'[^a-z0-9]+', ' ', t)
    got = {next((f for f, r in FAMILY if r.search(x)), None) for x in re.split(r'\band\b', t)} - {None}
    return got.pop() if len(got) == 1 else None


HOUSE_FAMILIES = {'roofline', 'icicle', 'window', 'vertical'}      # lights on the house itself


def quals(s):
    t = norm(s)
    return {q for q, r in QUALS.items() if re.search(r, t)}


def job(s):
    """What a moving head control string drives."""
    m = re.search(JOB, norm(s))
    return {'intensity': 'dimmer', 'colour': 'color'}.get(m[0], m[0]) if m else None


def voice(s):
    """'female' or 'male' when a singer's name says so, else ''."""
    t = norm(s)
    return ('female' if re.search(r'\b(female|woman|women|girls?|lady|ladies|mrs|mom)\b', t) else
            'male' if re.search(r'\b(male|man|men|boys?|guys?|mr|dad)\b', t) else '')


def part(s):
    t = norm(s)
    return next((p for p, r in PARTS if r.search(t)), None)


# ------------------------------------------------------------------ layout
def num(x, *keys, default=0):
    for k in keys:
        try:
            return int(float(x.get(k)))
        except (TypeError, ValueError):
            pass
    return default


def geometry(x):
    """(nodes, width, height), for the old parmN files and the newer named attributes."""
    d = (x.get('DisplayAs') or '').lower()
    if d == 'custom':
        if x.get('CustomModelCompressed'):
            n = len({c.split(',')[0] for c in x.get('CustomModelCompressed').split(';') if c})
        else:
            n = len({c for c in re.split(r'[,;|]', x.get('CustomModel') or '') if c.strip()})
        return n, num(x, 'CustomWidth', 'parm2'), num(x, 'CustomHeight', 'parm1')
    if d.startswith('dmx'):
        n = num(x, 'DmxChannelCount', 'parm1', default=1)
        return n, n, 1
    if d == 'window frame':
        t, s, b = num(x, 'TopNodes', 'parm1'), num(x, 'SideNodes', 'parm2'), num(x, 'BottomNodes', 'parm3')
        return t + 2 * s + b, max(t, b), s
    if d == 'cube':
        w, h, p = num(x, 'CubeWidth', 'parm1'), num(x, 'CubeHeight', 'parm2'), num(x, 'CubeDepth', 'parm3')
        return w * h * p, w * p, h
    if d == 'arches':
        a, n = num(x, 'NumArches', 'parm1', default=1), num(x, 'NodesPerArch', 'parm2')
        return a * n, n, a
    strings = num(x, 'NumStrings', 'PolyStrings', 'parm1', default=1)
    n = strings * num(x, 'NodesPerString', 'parm2')
    if 'matrix' in d or 'tree' in d or d == 'sphere':
        strands = max(1, strings * num(x, 'StrandsPerString', 'parm3', default=1))
        length = n // strands
        vertical = 'tree' in d or d == 'sphere' or x.get('Vertical') == 'true' or d.startswith('vert')
        return (n, strands, length) if vertical else (n, length, strands)
    return n, n, 1


def direction(x, w, h):
    """'vertical' or 'horizontal' for a line of lights, measured in the layout; None when it bends, slants or is no line."""
    d, val = (x.get('DisplayAs') or '').lower(), lambda k, e=0.0: float(x.get(k) or e)
    if d == 'poly line':
        try:
            p = [float(q) for q in (x.get('PointData') or '').split(',')]
        except ValueError:
            return None
        size, pts = [val('Scale' + a, 1) for a in 'XYZ'], list(zip(p[::3], p[1::3], p[2::3]))
        legs = [[(b - a) * s for a, b, s in zip(q, r, size)] for q, r in zip(pts, pts[1:])]
        if x.get('RotateZ') and abs(val('RotateZ')) > 10:
            return None
    elif d in ('single line', 'icicles') and x.get('X2') is not None:
        legs = [[val('X2'), val('Y2'), val('Z2')]]
    elif (d == 'custom' or 'matrix' in d) and w and h and min(w, h) <= .2 * max(w, h):     # a pole, or a one wide custom model
        turn = math.radians(val('RotateZ'))
        a, b = (w * val('ScaleX', 1), 0) if w > h else (0, h * val('ScaleY', 1))
        legs = [[a * math.cos(turn) - b * math.sin(turn), a * math.sin(turn) + b * math.cos(turn), 0]]
    else:
        return None
    run, rise = sum(math.hypot(a, c) for a, _, c in legs), sum(abs(b) for _, b, _ in legs)
    return 'vertical' if rise > 2 * run else 'horizontal' if run > 2 * rise else None


def sub_size(s):
    """Node count of a submodel, 0 when it is a sub-buffer."""
    n = 0
    for k, v in s.attrib.items():
        if re.fullmatch(r'line\d+', k):
            for c in v.split(','):
                m = re.fullmatch(r'\s*(\d+)(?:-(\d+))?\s*', c)
                if m:
                    n += abs(int(m[2] or m[1]) - int(m[1])) + 1
    return n


class Prop:
    """A model in a layout, with everything the matcher can learn about it."""

    def __init__(self, x):
        self.name = x.get('name')
        self.display = re.sub(r'\s*\d+$|^(horiz|vert) ', '', (x.get('DisplayAs') or '').lower())
        self.nodes, self.w, self.h = geometry(x)
        self.way = direction(x, self.w, self.h) if self.nodes >= 8 else None
        self.x, self.y = float(x.get('WorldPosX') or 0), float(x.get('WorldPosY') or 0)
        self.subs = [s.get('name') for s in x.findall('subModel')]
        self.subset = {norm(s) for s in self.subs if not re.fullmatch(r'(sub ?model|strand|node|part)? ?\d*', norm(s))}
        self.sub_nodes = {s.get('name'): sub_size(s) for s in x.findall('subModel')}
        # no lights at all: a heading in the submodel list ("**WHOLE SPINNER"), never worth an effect
        self.empty = {s.get('name') for s in x.findall('subModel') if s.get('type', 'ranges') == 'ranges' and not sub_size(s)}
        self.faces = [f.get('Name') for f in x.findall('faceInfo')]
        self.drawn = [f for f in x.findall('faceInfo') if f.get('Type') != 'Matrix' and
                      sum(1 for k, w in f.items() if k.startswith('Mouth') and 'Color' not in k and w) >= 3]
        self.aliases = [a.get('name') for q in ('aliases/alias', 'alias', 'Aliases/alias') for a in x.findall(q)]
        self.sub_alias = {s.get('name'): [a.get('name') for a in s.iter('alias')] for s in x.findall('subModel')}
        self.channels = x.get('NodeNames') or ''
        self.controller = x.get('Controller') or ''
        self.view = x.get('LayoutGroup') or 'Default'
        self.start = (x.get('StartChannel') or '').strip()
        self.skip = ('inactive' if x.get('Active') == '0' else
                     'picture only' if self.display == 'image' else
                     'shadow of ' + x.get('ShadowModelFor') if x.get('ShadowModelFor') else
                     'null pixel' if 'null' in norm(self.name).split() else '')
        f = family(self.name)
        if self.display.startswith('dmx'):
            f = 'mover'
        elif self.display == 'icicles':
            f = 'icicle'
        elif f == 'matrix' and self.display != 'matrix' and self.nodes < 400 and family(after_matrix(self.name)):
            f = family(after_matrix(self.name))         # "Matrix L Candy Cane": a cane by the matrix, named last
        elif self.display in SHAPED and f in ('minitree', 'megatree', 'spiraltree'):
            f = SHAPED[self.display]                    # "TREE SPHERE" is a sphere model (hung in a tree): a sphere
        elif re.match('tree', self.display) and f in (None, 'minitree', 'tree part') and f != 'invertedtree':
            f = 'megatree' if self.nodes >= 800 else 'minitree'     # any tree model: 360, flat or ribbon
        elif self.display == 'star' and f not in ('treestar', 'snowflake'):
            f = 'star'
        if f == 'singer' and (self.display == 'matrix' or re.search(r'\bmatri', norm(self.name))):
            f = 'matrix'                                # a matrix may sing, but it is a matrix first
        elif f in (None, 'singer') and self.display != 'matrix' and self.faces and not self.drawn and not any(
                q.get('Type') == 'Matrix' for q in x.findall('faceInfo')):
            f = 'face part'                             # a face without a mouth: the hair ribbon or hat of a singer
        elif f not in ('matrix', 'megatree') and self.drawn and (
                not f or sum(bool(re.search(r'\b(eyes?|mouth|lips?)\b', norm(q))) for q in self.subs) >= 2):
            f = 'singer'
        elif not f and self.faces:                      # only picture faces: it is a screen
            f = 'matrix'
        elif not f and self.nodes == 1:                 # one big pixel behaves like a flood light
            f = 'flood'
        elif not f and len(self.subs) >= 10 and len({part(x) for x in self.subs} & {
                'spiral', 'ring', 'petal', 'spoke', 'star', 'burst', 'diamond'}) >= 4:
            f = 'spinner'                               # rings, petals and spokes: a spinner whatever its name
        self.family = (f or DISPLAY.get(self.display) or family(' '.join(self.aliases))
                       or self.mostly(self.subs) or 'other')


    @staticmethod
    def mostly(subs):
        """The prop type that at least half of the submodel names point to."""
        got = collections.Counter(f for f in map(family, subs) if f).most_common(1)
        return got[0][0] if got and got[0][1] * 2 >= len(subs) else None

    def best_face(self, want):
        """The face to sing with: the vendor's name if it exists, else the fullest own one in its own colours."""
        if want in self.faces or not self.drawn:
            return want
        own = words(self.name)

        def rate(f):
            n = words(f.get('Name'))
            parts = [any(k.startswith(x) and 'Color' not in k and w for k, w in f.items()) for x in ('Eyes', 'FaceOutline')]
            return (3 * bool(own & n) + 2 * (f.get('CustomColors') == '1') + sum(parts)
                    - 4 * bool(n & {'dark', 'test', 'shadow', 'off'}))
        return max(self.drawn, key=rate).get('Name')

    def aspect(self):
        return self.w / self.h if self.h else 1


class Layout:
    def __init__(self, path):
        self.folder, self._rows = os.path.dirname(os.path.abspath(path)), None
        r = etree.parse(path, PARSER).getroot()
        groups = r.find('modelGroups').findall('modelGroup')
        self.props = {x.get('name'): Prop(x) for x in r.find('models').findall('model')}
        self.raw_groups = {g.get('name'): [t for t in (g.get('models') or '').split(',') if t] for g in groups}
        self.group_alias = {g.get('name'): [a.get('name') for a in g.iter('alias')] for g in groups}
        self.leaf = {g: self._leaves(g) for g in self.raw_groups}

    def _leaves(self, g, depth=0):
        out = []
        for t in self.raw_groups.get(g, []):
            if t in self.raw_groups and depth < 8:
                out += self._leaves(t, depth + 1)
            elif t.split('/')[0] in self.props:
                m, _, x = t.partition('/')              # "default": every node of the prop, not named for a part
                out.append(m if x and not part(x) and self.props[m].sub_nodes.get(x, 0) >= .95 * self.props[m].nodes > 0 else t)
        return list(dict.fromkeys(out))

    def models_of(self, name):
        if name in self.leaf:
            return {t.split('/')[0] for t in self.leaf[name]}
        return {name.split('/')[0]} & set(self.props)

    def whole(self, g):
        """Group made of entire models (a big group may hold a few submodels)."""
        l = self.leaf[g]
        if len(l) <= 20:
            return bool(l) and not any('/' in t for t in l)
        return len({t.split('/')[0] for t in l if '/' in t}) <= .15 * len(self.models_of(g))

    def line(self, n):
        """A string of lights along the house: an edge, a gutter, a window side or frame."""
        p = self.props[n]
        return p.family != 'mover_ctl' and p.nodes >= 8 and (min(p.w, p.h) <= 2 or p.family == 'window')

    def facing(self, g):
        """'vertical', 'horizontal' or 'outline' for a group of house lines of that kind, whatever props they are on."""
        t, ms = re.sub(r'\b(no|without|minus)\b.*', '', norm(g)), self.models_of(g)
        if family(t) not in (None, 'vertical', 'roofline') or sum(map(self.line, ms)) < .7 * len(ms) or len(ms) < 2:
            return None
        up, flat = re.search(r'\bver\w{0,2}cals?\b|\bverts?\b', t), re.search(r'\bhoriz', t)
        if bool(up) != bool(flat):
            return 'vertical' if up else 'horizontal'
        return 'outline' if re.search(r'\boutlines?\b', t) and (
            up or len(self.mix(g)) > 1 or re.search(r'\b(house|home|building)\b', t)) else None

    def house_size(self, g):
        return self.whole(g) and len(self.mix(g)) >= 5 and len(self.models_of(g)) >= .3 * len(self.live())

    def over(self, g):
        """Where a whole-house group lives in the master view: True at the bottom, drawn over everything ("Override");
        False at the top, a background; None unknown. Its name tells, or else the sequences in the show folder."""
        if re.search(r'\b(override|overlay|last|bottom)\b', norm(g)):
            return True
        if self._rows is None:
            self._rows = collections.defaultdict(list)
            files = [os.path.join(self.folder, f) for f in os.listdir(self.folder) if f.lower().endswith('.xsq')]
            files = sorted((f for f in files if os.path.getsize(f) < 6e7), key=os.path.getmtime)
            for f in files[::max(1, len(files) // 15)]:     # a spread of old and new ones
                with open(f, 'rb') as h:
                    m = re.search(rb'<DisplayElements>.*?</DisplayElements>', h.read(), re.S)
                try:
                    names = [e.get('name') for e in etree.fromstring(m[0]) if e.get('type') == 'model'] if m else []
                except etree.XMLSyntaxError:
                    continue
                if len(names) >= 20:
                    for i, n in enumerate(names):
                        self._rows[n].append(i / len(names))
        at = sorted(self._rows.get(g, []))
        mid = at[len(at) // 2] if at else .5
        return True if mid >= .75 else False if mid <= .25 else None

    def adopt(self):
        """Props whose name says nothing ("Gable Left") take the type of the group made for them ("House Outline")."""
        for p in self.props.values():                   # "@Other:1" with the same size sits on Other's channels
            m = re.fullmatch(r'@(.+):1', p.start)
            if m and not p.skip and m[1] in self.props and self.props[m[1]].nodes == p.nodes:
                p.skip = 'shadow of ' + m[1]
        # a measuring stick or other helper: wired to nothing, kept outside the main view, in no group
        main = collections.Counter(p.view for p in self.props.values() if p.display != 'image').most_common(1)
        grouped = {m for g in self.leaf for m in self.models_of(g)}
        for n, p in self.props.items():
            if (not p.skip and main and p.view != main[0][0] and p.controller.lower() == 'no controller'
                    and n not in grouped):
                p.skip = 'helper, not a prop (no controller, outside the main view, in no group)'
        for g in sorted(self.leaf, key=lambda g: len(self.leaf[g])):
            f = family(g)
            if f and self.whole(g):
                c = self.mix(g)
                if c['other'] and c['other'] + c[f] >= .85 * sum(c.values()):
                    for n in self.models_of(g):
                        if self.props[n].family == 'other':
                            self.props[n].family = f

    def single_kind(self, g):
        """One prop type throughout, or nearly so."""
        c = self.mix(g)
        return bool(c) and c.most_common(1)[0][1] >= .85 * sum(c.values())

    def kin_of(self, g):
        return self.mix(g).most_common(1)[0][0]

    def mix(self, g):
        return collections.Counter(self.props[m].family for m in sorted(self.models_of(g)))   # sorted: ties always fall the same way

    def live(self):
        return [n for n, p in self.props.items() if not p.skip and p.nodes]


# ------------------------------------------------------------------ vendor package
def unpack(src, tmp, sequence=None):
    """(sequence, vendor layout) from a package or a folder; backups and renamed copies are passed over."""
    if os.path.isdir(src):
        files = [os.path.join(d, f) for d, _, fs in os.walk(src) for f in fs]
        names = {f: os.path.relpath(f, src).replace(os.sep, '/') for f in files}
    else:
        names = {}
        try:
            with zipfile.ZipFile(src) as z:
                for k, i in enumerate(z.infolist()):
                    n = i.filename.replace('\\', '/')
                    if n.lower().endswith(('.xsq', 'xlights_rgbeffects.xml')) and '__MACOSX' not in n:
                        os.makedirs(os.path.join(tmp, str(k)), exist_ok=True)
                        p = os.path.join(tmp, str(k), os.path.basename(n))
                        with open(p, 'wb') as f:
                            f.write(z.read(i))
                        names[p] = n
        except (OSError, zipfile.BadZipFile) as e:
            sys.exit('cannot open %s as a .zip or .xsqz package: %s' % (src, e))
    backup = lambda f: bool(re.search(r'(^|/)(backup|_lost)', names[f], re.I))
    xsq = [f for f in names if f.lower().endswith('.xsq')]
    lay = [f for f in names if os.path.basename(f).lower() == 'xlights_rgbeffects.xml']
    if not xsq or not lay:
        sys.exit('the package needs the sequence (.xsq) and the vendor layout (xlights_rgbeffects.xml); found only: %s'
                 % (', '.join(os.path.basename(f) for f in xsq + lay) or 'neither'))
    if sequence:
        xsq = [f for f in xsq if sequence.lower() in names[f].lower()] or sys.exit(
            'no sequence called "%s"; the package has: %s' % (sequence, ', '.join(names[f] for f in xsq)))
    pick = min(xsq, key=lambda f: (backup(f), -os.path.getsize(f)))
    others = [names[f] for f in xsq if f != pick and not backup(f)]
    if others:
        print('using %s; choose another with --sequence: %s' % (names[pick], ', '.join(others)))
    return pick, min(lay, key=lambda f: (backup(f), names[f].count('/')))


RANK = 'count'         # 'count' (number of effects) or 'time' (seconds covered); count tested better (2026-12-17)


class Use:
    def __init__(self, name):
        self.row = 0
        self.name, self.n, self.sec, self.kinds, self.fx = name, 0, 0.0, collections.Counter(), []

    @property
    def time(self):
        """Seconds the row lights anything: effects on several layers at once count once."""
        out, end = 0, -1
        for a, b, *_ in sorted(self.fx):
            if b > end:
                out += b - max(a, end)
                end = b
        return out / 1000

    @property
    def w(self):
        """How much of the vendor's work a row carries, for ranking: time covered, or effect count."""
        return self.time if RANK == 'time' else self.n


def usage(xsq):
    """What the vendor actually sequenced: {element or element/submodel: Use}."""
    r = etree.parse(xsq, PARSER).getroot()
    uses, timing, faces = {}, [], {}
    db = [x.text or '' for x in r.find('EffectDB')]

    def add(name, fx):
        if not fx:
            return
        u = uses.setdefault(name, Use(name))
        u.n += len(fx)
        for e in fx:
            u.sec += (int(e.get('endTime')) - int(e.get('startTime'))) / 1000
            u.kinds[e.get('name')] += 1
            u.fx.append((int(e.get('startTime')), int(e.get('endTime')), e.get('name'), e.get('ref'), e.get('palette')))
            if e.get('name') == 'Faces':
                t = db[int(e.get('ref') or 0)]
                got = [re.search('Faces_%s=([^,]*)' % k, t) for k in ('FaceDefinition', 'TimingTrack')]
                faces.setdefault(name, []).append(tuple(g[1] if g else '' for g in got))
    for e in r.find('ElementEffects'):
        if e.get('type') == 'timing':
            timing.append(e.get('name'))
            continue
        add(e.get('name'), e.findall('EffectLayer/Effect'))
        if e.get('name') in uses:
            uses[e.get('name')].row = len(uses)
        for s in e:
            if s.tag != 'EffectLayer':
                add('%s/%s' % (e.get('name'), s.get('name') or s.tag), list(s.iter('Effect')))
    for u in uses.values():                     # same fingerprint = the very same effects
        u.sig = hashlib.md5(repr(sorted(u.fx, key=repr)).encode()).hexdigest()
    return uses, timing, faces


# ------------------------------------------------------------------ sets of like props
class PropSet:
    """Props that are the same physical thing (vendor: plus props the vendor sequences together)."""

    def __init__(self, lay, names):
        self.lay = lay
        self.names = sorted(names, key=lambda n: (lay.props[n].x, n))
        self.p = [lay.props[n] for n in self.names]
        self.nodes = sorted(q.nodes for q in self.p)[len(self.p) // 2]
        self.family = collections.Counter(q.family for q in self.p).most_common(1)[0][0]
        self.display = collections.Counter(q.display for q in self.p).most_common(1)[0][0]
        self.subset = set().union(*[q.subset for q in self.p])
        self.aspect = sorted(q.aspect() for q in self.p)[len(self.p) // 2]
        ways = {q.way for q in self.p}
        self.way = ways.pop() if len(ways) == 1 else None
        self.groups = [g for g in lay.leaf if lay.whole(g) and lay.models_of(g) == set(self.names)]
        self.group = min(self.groups, key=len) if self.groups and len(self.names) > 1 else None
        self.near = None
        if not self.group and len(self.names) > 1:      # a somewhat wider group named for this prop type
            c = [g for g in lay.leaf if set(self.names) <= set(lay.leaf[g]) and set(self.names) < lay.models_of(g) and family(g) == self.family
                 and len(lay.models_of(g)) <= 3 * len(self.names)]
            self.near = min(c, key=lambda g: len(lay.models_of(g))) if c else None
        self.label = self.group or (self.names[0] if len(self.p) == 1 else
                                    '%s +%d more' % (self.names[0], len(self.p) - 1))
        self.els, self.weight, self.sings = [], 0, []
        if self.family == 'other':
            self.family = next((f for f in map(family, self.groups) if f), 'other')
        self.part_groups = {g for g in lay.leaf if any('/' in t for t in lay.leaf[g]) and not any(t in self.names for t in lay.leaf[g])}


def stem(n):
    n = re.sub(r'([a-z])([A-Z])', r'\1 \2', n).lower()
    n = re.sub(r'[^a-z0-9]+', ' ', n)
    return re.sub(r'\b\d*(ll|rr|[lrm]|bl|br)\b|\b(left|right)\b|\d+', ' ', n).split()


def cluster(lay, names, joins=()):
    par = {n: n for n in names}

    def find(a):
        while par[a] != a:
            a = par[a]
        return a
    by = collections.defaultdict(list)
    for n in names:
        p = lay.props[n]
        by[p.family, p.display, ' '.join(stem(n))].append(n)
    for k in by.values():
        for n in k[1:]:
            mate = next((m for m in k if m != n and find(m) != find(n) and
                         ratio(lay.props[n].nodes, lay.props[m].nodes) > .6), None)
            if mate:
                par[find(n)] = find(mate)
    for j in joins:
        j = [n for n in sorted(j) if n in par]
        for n in j[1:]:
            par[find(n)] = find(j[0])
    out = collections.defaultdict(list)
    for n in names:
        out[find(n)].append(n)
    return [PropSet(lay, v) for v in out.values()]


# ------------------------------------------------------------------ scoring
WEIGHTS = dict(name=.22, family=.30, type=.10, dims=.16, submodels=.22)


def evidence(v, t):
    """Signals between a vendor set and a target set -> (score, {signal: 0..1}, reason)."""
    vn = {norm(n) for n in v.names + v.groups}
    tn = {norm(n) for n in t.names + t.groups}
    al = {norm(a) for p in t.p for a in p.aliases if '/' not in a}
    al |= {norm(a) for g in t.groups for a in t.lay.group_alias.get(g, [])}
    fam = 1.0 if v.family == t.family != 'other' else AFF.get((v.family, t.family), 0)
    if {v.family, t.family} & {'mover', 'mover_ctl'} and v.family != t.family:
        return 0, {}, ''
    if v.family == 'mover_ctl' and not {job(n) for n in v.names} & {job(n) for n in t.names}:
        return 0, {}, ''                                # a shutter string must never drive pan or tilt
    if 'face part' in (v.family, t.family):
        return 0, {}, ''
    if v.family != t.family and {v.way, t.way} == {'vertical', 'horizontal'}:
        return 0, {}, ''                                # railings are no house verticals
    s = dict(exact=float(bool(vn & tn)), alias=float(bool(vn & al)), family=fam,
             name=max(name_like(a, b) for a in v.names[:6] + [v.label] for b in t.names[:6] + [t.label]),
             type=float(v.display == t.display),
             dims=.5 * ratio(v.nodes, t.nodes) ** .5 + .2 * ratio(v.aspect, t.aspect) ** .5
             + .3 * ratio(len(v.names), len(t.names)) ** .5)
    bare = lambda n: frozenset(words(n) - set(QUALS))
    if not s['alias'] and {bare(a) for a in al if len(bare(a)) > 1} & {bare(b) for b in v.names + v.groups}:
        s['alias'] = 1.0
    if not s['alias'] and max([name_like(a, b) for a in al for b in v.names[:6] + [v.label]] or [0]) >= .6:
        s['alias'] = .6
    both, small = v.subset & t.subset, min(len(v.subset), len(t.subset))
    if small:
        s['submodels'] = (1 if len(both) >= 3 else .3) * len(both) / small
    else:
        s['submodels'] = 0 if v.subset or t.subset else .5
    same = small and len(both) >= 8 and len(both) / small > .5
    if same:
        fam = s['family'] = 1.0
    score = sum(WEIGHTS[k] * s[k] for k in WEIGHTS) + (.35 if same else 0)
    if s['exact'] and fam:
        score += .40
    elif s['alias'] and fam:
        score += .25 * fam * s['alias']
    if not fam:
        score *= .35
    why = ['same product'] if same else []
    why += ['exact name'] if s['exact'] else ['alias'] if s['alias'] == 1 else ['near alias'] if s['alias'] else []
    if not same:
        why.append('same prop type' if fam == 1 else '%s suits %s' % (v.family, t.family) if fam else 'fallback')
    if s['type'] and v.display != 'custom':
        why.append('model type')
    if len(both) >= 3 and not same:
        why.append('%d shared submodels' % len(both))
    if ratio(v.nodes, t.nodes) >= .7:
        why.append('size')
    return score, s, ', '.join(why)


def part_score(a, b, alias=()):
    """How alike two submodels or part groups are."""
    na, nb = norm(a), norm(b)
    if na == nb or na in alias:
        return 1.0
    pa, pb = part(a), part(b)
    s = .55 * jac(words(a), words(b)) + (.35 if pa and pa == pb else 0)
    qa, qb = quals(a), quals(b)
    if qa & qb:
        s += .12
    if any(OPPOSITE[q] in qb for q in qa) or ('ccw' in nb) != ('ccw' in na):
        s -= .3
    return min(s, .94)


# ------------------------------------------------------------------ planning
class Plan:
    def __init__(self, v, t, uses, faces, ov):
        self.v, self.t, self.uses, self.faces, self.ov = v, t, uses, faces, ov
        self.rows, self.notes, self.taken_targets = [], [], set()
        self.lit = collections.defaultdict(set)
        self.led = collections.defaultdict(set)         # prop or submodel -> sources it has through a line group

    def weight(self, names):
        return sum(self.uses[n].w for n in names if n in self.uses)

    def put(self, target, source, why, conf, layer):
        if target in self.taken_targets or target in self.ov.get('skip_targets', []):
            return
        if layer != 'line' and all(source in got for got in map(self.on_lines, self.t.leaf.get(target, [target]))):
            return                                      # it already has these effects through a line group
        self.taken_targets.add(target)
        if layer == 'line':
            for n in self.t.leaf[target]:
                self.led[n].add(source)
        self.rows.append(dict(target=target, source=source, why=why, confidence=conf, layer=layer,
                              effects=self.weight([source])))
        if layer != 'house':
            for m in self.t.models_of(target):
                self.lit[m].add(source)

    def on_lines(self, n):
        """Sources that reach nearly all of a prop (or submodel) through the line groups."""
        m, _, x = n.partition('/')
        p = self.t.props[m]
        if x:
            return self.led[n] | self.led[m]
        got = collections.Counter()
        for k in list(self.led):
            if k.split('/')[0] == m:
                for s in self.led[k]:
                    got[s] += p.nodes if k == m else p.sub_nodes.get(k[len(m) + 1:], 0)
        return {s for s, c in got.items() if c >= .8 * p.nodes}

    def lined(self, names):
        return all(sum(p.nodes if k == m else p.sub_nodes.get(k[len(m) + 1:], 0) for k in self.led
                       if k.split('/')[0] == m) >= .8 * p.nodes for m, p in ((m, self.t.props[m]) for m in names))

    # --- house lines: matched on their direction, whatever mix of edges, windows and gutters they are made of
    def lines(self):
        v, t = self.v, self.t
        homed = {r['source'] for r in self.rows} | self.house_src
        for s in sorted(self.uses, key=lambda n: -self.uses[n].w):
            way = v.facing(s) if s in v.leaf and s not in homed else None
            if not way:
                continue
            ice = 'icicle' in v.mix(s)
            best = [(name_like(s, d) + .2 * ratio(len(v.models_of(s)), len(t.models_of(d))) + .3 * (ice == ('icicle' in t.mix(d))), d)
                    for d in t.leaf if d not in self.taken_targets and t.facing(d) == way and quals(s) == quals(d)]
            if best:
                self.put(max(best)[1], s, 'house lines, %s' % way, 'high', 'line')

    def kin(self, lay, n):
        """Main prop family of any element."""
        c = lay.mix(n) if n in lay.leaf else collections.Counter(lay.props[m].family for m in sorted(lay.models_of(n)))
        return c.most_common(1)[0][0] if c else None

    # --- exact names first: same name, same kind of element, related prop type
    def exact(self):
        v, t = self.v, self.t
        names = {}
        for n in list(t.leaf) + t.live():
            names.setdefault((norm(n), n in t.leaf), n)
            for x in t.props[n].subs if n in t.props and n not in t.leaf else []:
                names.setdefault((norm(n) + '/' + anyorder(x), False), '%s/%s' % (n, x))
        for n in sorted(self.uses, key=lambda n: (n not in t.leaf and n not in t.props, -self.uses[n].w)):
            m, _, x = n.partition('/')
            same = n in t.leaf if n in v.leaf else n in t.props and n not in t.leaf and not t.props[n].skip
            d = n if same else names.get((norm(m) + ('/' + anyorder(x) if x else ''), n in v.leaf))
            if not d and x and x.lower().startswith('strand'):
                d = names.get((norm(m), m in v.leaf))
                d = d and '%s/%s' % (d, x)
            fa, fb = self.kin(v, n), self.kin(t, d) if d else None
            mixed = d and n in v.leaf and not v.single_kind(n) and not t.single_kind(d)
            if not d or not (fa == fb or AFF.get((fa, fb), 0) or mixed and t.over(d) in (None, self.on_top(n))):
                continue
            if 'mover' in (fa, fb) and n in v.props and v.props[n].channels != t.props[d].channels:
                continue
            wide = d in t.leaf and len(t.mix(d)) >= 5 and len(t.models_of(d)) >= 10
            # a wide mixed group is one more layer; its props still need their own mapping
            self.put(d, n, 'exact name', 'high', 'part' if '/' in d else 'house' if wide else 'exact')

    def straight_movers(self):
        """Head n to head n, and dimmer/shutter strings to the same function, with no channel conversion."""
        v, t = self.v, self.t
        no = lambda n: (re.findall(r'\d+', n) or [''])[-1].lstrip('0')
        heads = {no(n): n for n in t.live() if t.props[n].family == 'mover'}
        for n in self.uses:
            m = n.split('/')[0]
            f = v.props[m].family if m in v.props else None
            if f == 'mover' and no(m) in heads:
                d, x = heads[no(m)], n[len(m) + 1:]
                to = x if not x or x.lower().startswith('strand') else next(
                    (y for y in t.props[d].subs if norm(y) == norm(x) or job(x) and job(y) == job(x)), None)
                if to is None:
                    self.notes.append('"%s" has no submodel "%s", so those effects are left out.' % (d, x))
                    continue
                same = v.props[m].channels == t.props[d].channels
                self.put(d + ('/' + to if to else ''), n, 'straight map' if same else 'straight map; channel order differs', 'high' if same else 'low', 'mover')
                if not same:
                    self.notes.append('Moving heads are mapped straight across as asked, but the DMX channel order differs '
                                      '(vendor: %s | layout: %s).' % (v.props[m].channels, t.props[d].channels))
            elif f == 'mover_ctl':
                d = next((x for x, q in t.props.items() if q.family == 'mover_ctl' and job(x) and job(x) == job(m)), None)
                if d:
                    self.put(d + n[len(m):], n, 'straight map, same function', 'medium', 'mover')

    # --- vendor groups still without a home: find the layout group with the most similar make-up
    def wide(self):
        v, t, used = self.v, self.t, {r['source'] for r in self.rows}

        def make(lay, g):
            c = lay.mix(g)
            q = sum(x * x for x in c.values()) ** .5
            return {f: x / q for f, x in c.items()}
        def near(lay, g):
            """Made of whole props, give or take a part or two (the star in a wreath among "All Stars")."""
            return lay.whole(g) or len(lay.leaf[g]) >= 6 and sum('/' in x for x in lay.leaf[g]) <= .15 * len(lay.leaf[g])
        for g in sorted(self.uses, key=lambda n: -self.uses[n].w):
            if g in used or g not in v.leaf or not near(v, g) or g in self.house_src:
                continue
            a, best = make(v, g), []
            for d in t.leaf:
                if d in self.taken_targets or not t.leaf[d] or not near(t, d) or t.house_size(d) and t.over(d):
                    continue
                b = make(t, d)
                like = sum(a[f] * b.get(f, 0) for f in a)
                qa, qb = quals(g), quals(d)
                if any(OPPOSITE[q] in qb for q in qa) or (qa ^ qb):
                    continue
                best.append((.7 * like + .2 * name_like(g, d) + .1 * ratio(len(v.leaf[g]), len(t.leaf[d])), d))
            if best and max(best)[0] >= .72:
                self.put(max(best)[1], g, 'group with a similar mix of props', 'medium', 'group')

    def on_top(self, g):
        """Whether the vendor lists a whole-house group below most other rows, so it draws over them."""
        rows = [u.row for n, u in self.uses.items() if '/' not in n and n not in self.house_src]
        return bool(rows) and sum(x < self.uses[g].row for x in rows) > len(rows) / 2

    # --- area groups: "ALL Yard" is every prop in the yard, whatever kind, not a group of one prop type
    @staticmethod
    def area(lay, g):
        """'yard', 'house' or None: whether a group is a part of the display, whatever props stand there.

        Yard: 3+ kinds of prop, no house lights (rooflines, icicles, windows, verticals), a quarter of the yard or more.
        House: 3+ kinds of prop, nearly all the house lights, and 5% to half of the yard (only
        house lights, give or take a stray prop, is a group of lines, which the line rules place).
        """
        cache = lay.__dict__.setdefault('_areas', {})
        if g not in cache:
            live = set(lay.live())
            house = {n for n in live if lay.props[n].family in HOUSE_FAMILIES}
            yard = live - house
            mem = set(lay.models_of(g)) & live
            on_house, in_yard = len(mem & house), len(mem & yard)
            cache[g] = (None if len({lay.props[n].family for n in mem}) < 3
                        else 'yard' if not on_house and in_yard >= .25 * len(yard)    # a wide area, not "All Stars"
                        else 'house' if house and on_house >= .9 * len(house) and .05 * len(yard) <= in_yard <= .5 * len(yard) else None)
        return cache[g]

    def yard(self):
        """Area groups the whole-house step left without a home. They pair by rank, the biggest with the biggest,
        among groups with the same left/right words: two displays hang different props on the house, so their
        shares of the yard differ even for the same area."""
        for kind in ('yard', 'house'):
            homed = {r['source'] for r in self.rows}
            by_size = lambda lay: sorted((g for g in lay.leaf if self.area(lay, g) == kind),
                                         key=lambda g: -len(lay.models_of(g)))
            vs_all, ts_all = by_size(self.v), by_size(self.t)
            for side in ({'left'}, {'right'}, set()):
                vs = [g for g in vs_all if quals(g) & {'left', 'right'} == side]
                ts = [d for d in ts_all if quals(d) & {'left', 'right'} == side]
                for rank, g in enumerate(vs):
                    if g in self.uses and g not in homed and rank < len(ts) and ts[rank] not in self.taken_targets:
                        self.put(ts[rank], g, 'area group: the same part of the display (the %s%s)'
                                 % (kind, '' if rank == 0 else ', by size'), 'medium', 'house')

    # --- whole-house groups: match on which prop families each one leaves out
    def house(self):
        shared = sorted({p.family for p in self.v.props.values()} & {self.t.props[n].family for n in self.t.live()})

        def share(lay, g):
            c, every = lay.mix(g), collections.Counter(lay.props[n].family for n in lay.live())
            return {f: min(1, c[f] / every[f]) if every[f] else 0 for f in shared}  # a family with no live prop: none of it

        def big(lay):
            return [g for g in lay.leaf if lay.house_size(g)]
        def without(g):
            m = re.search(r'\b(no|minus|without)\b(.*)', norm(g))
            return {f for f in ('matrix', 'megatree', 'stake', 'yardline', 'arch') if m and (
                f in {family(w) for w in re.split(r' no | and |minus', m[2])})}
        src, dst = [g for g in big(self.v) if g in self.uses], big(self.t)
        self.house_src = set(src)
        t_over = {d: self.t.over(d) for d in dst} if src else {}
        for s in sorted(src, key=lambda g: -self.uses[g].w):
            a, best = share(self.v, s), []
            low = self.on_top(s)
            for d in dst:                           # a background never goes to an "Override" group, nor the reverse
                if (d not in self.taken_targets and t_over[d] in (None, low)
                        and quals(s) & {'left', 'right'} == quals(d) & {'left', 'right'}
                        and (self.area(self.v, s) == 'house') == (self.area(self.t, d) == 'house')):  # house only to house
                    b = share(self.t, d)
                    alike = 1 - sum(abs(a[f] - b[f]) for f in a) / len(a)
                    ws, wd = without(s), without(d)     # leaving out too much beats lighting what the vendor left out
                    ex = .2 if ws == wd else -.25 * len(ws - wd) - .03 * len(wd - ws)
                    best.append((alike + ex + (.15 if t_over[d] == low else 0) + .05 * name_like(s, d)
                                 + (1 if norm(s) == norm(d) else 0), alike, d))
            if best and s not in {r['source'] for r in self.rows}:
                _, alike, d = max(best)
                self.put(d, s, '%s, covers the same prop types (%d%% alike)' % (
                    'drawn over everything' if low else 'background', round(100 * alike)),
                         'high' if alike > .85 else 'medium', 'house')
            elif not best and s not in {r['source'] for r in self.rows}:
                self.notes.append('Vendor group "%s" is %s, and the layout has no free whole-house group at that place.'
                                  % (s, 'drawn over everything' if low else 'a background'))

    # --- sets of like props
    def sets(self):
        v, t, uses = self.v, self.t, self.uses
        seq = {n: v.models_of(n) for n in uses if n not in self.house_src and v.models_of(n)}
        joins = [ms for n, ms in seq.items() if n in v.leaf and v.whole(n) and v.single_kind(n)]
        every = sorted(set().union(*seq.values()))
        kinds = [set(k.names) for k in cluster(v, every)]
        own = [k for k in kinds if any(ms == k and n in v.leaf for n, ms in seq.items())]
        joins = [j for j in joins if sum(k <= j for k in own) < 2]
        self.vsets = cluster(v, every, joins)
        for s in self.vsets:
            # a group over several sets of one type ("Spinners" over the big and the small ones) counts for each set
            s.els = [n for n, ms in seq.items() if ms <= set(s.names) or
                     n in v.leaf and v.single_kind(n) and set(s.names) < ms and v.kin_of(n) == s.family]
            s.weight = self.weight(s.els)
            s.sings = [n for n in s.els if n in self.faces and v.props[n].family == 'singer']
        self.vsets = [s for s in self.vsets if s.weight]
        for n in seq:
            if not any(n in s.els for s in self.vsets):
                self.notes.append('Vendor group "%s" spans several prop types, so its own effects are not mapped.' % n)
        self.tsets = cluster(t, t.live())
        pairs = []
        for a in self.vsets:
            for b in self.tsets:
                sc, sig, why = evidence(a, b)
                if a.sings and b.family != 'singer' and not (
                        any(p.drawn for p in b.p) and b.family not in ('megatree', 'matrix', 'sign')):
                    sc *= .2
                if b.family == 'singer' and not a.sings:
                    sc *= .4
                if sc:
                    land = self.landing(a, b)
                    if land < .5:
                        why += ', only %d%% of its effects fit' % round(100 * land)
                    pairs.append((sc * (.65 + .35 * land), a, b, sig, why))
        self.pairs, self.done = pairs, {}
        top, kin = collections.defaultdict(float), set()
        for sc, a, b, sig, _ in pairs:
            top[id(b)] = max(top[id(b)], sc)
            if a.family == b.family and sc >= .42:
                kin.add(id(b))

        def suits(p):
            """A prop does not give up a much better or same-type match just to spread the vendor props."""
            sc, a, b, sig, _ = p
            return sc >= top[id(b)] - .25 and (id(b) not in kin or sig['family'] == 1 or sig['alias'] or sig['submodels'] >= .25)
        taken = collections.Counter()

        def choose(p, role):
            self.done[id(p[2])] = (p, role)
            taken[id(p[1])] += 1
        for b in self.tsets:
            for k, want in self.ov.get('sets', {}).items():
                if k in {b.label, *b.names, *b.groups} and id(b) not in self.done:
                    c = [p for p in pairs if p[2] is b and want in {p[1].label, *p[1].names, *p[1].groups, *p[1].els}]
                    if c:
                        choose(c[0], 'override')
        # each vendor set gets its best home first (busy ones first when close); the rest reuse
        per = sum(u.w for u in self.uses.values()) / max(1, sum(u.n for u in self.uses.values()))   # weight of one effect
        for p in sorted(pairs, key=lambda p: -(p[0] + min(.05, p[1].weight / per / 8000))):
            if p[0] >= .42 and suits(p) and id(p[2]) not in self.done and not taken[id(p[1])]:
                choose(p, 'primary')
        # still homeless: take over from a set that fits a free prop just as well (two mega trees, two vendor trees)
        for p in sorted(pairs, key=lambda p: -p[0]):
            q, role = self.done.get(id(p[2]), (None, ''))
            if p[0] >= .42 and suits(p) and not taken[id(p[1])] and role == 'primary' and p[3]['family'] == 1:
                free = [r for r in pairs if r[1] is q[1] and id(r[2]) not in self.done and r[0] >= q[0] - .05]
                if free:
                    taken[id(q[1])] -= 1
                    choose(max(free, key=lambda r: r[0]), 'primary')
                    choose(p, 'primary')
        for b in self.tsets:
            c = [p for p in pairs if p[2] is b]
            if id(b) in self.done or not c:
                continue
            p = max(c, key=lambda p: p[0] - .05 * min(3, taken[id(p[1])]))
            if p[0] >= .24 and p[3]['family']:
                choose(p, 'reuse')
        self.choir = []
        for b in sorted(self.tsets, key=lambda s: s.label):
            if id(b) in self.done and self.done[id(b)][1] == 'reuse' and self.lined(b.names):
                continue                                # the line groups light it; no filler needed
            if id(b) in self.done and not all(n in self.by_name for n in b.names):
                self.expand(self.done[id(b)][0])
            elif id(b) in self.done and not self.done[id(b)][0][1].sings:
                self.parts(self.done[id(b)][0][1], b)   # matched by name: still place its other submodels
        # a vendor prop that found no home still lends its parts to free submodels of the same kind of prop
        for a in self.vsets:
            if taken[id(a)] or not any('/' in n or not self.is_whole(a, n) for n in a.els):
                continue
            c = [p for p in pairs if p[1] is a and p[3]['family'] == 1 and p[2].subset and id(p[2]) in self.done]
            if c:
                self.parts(a, max(c, key=lambda p: (p[3]['submodels'], p[0]))[2], spare=True)
        self.settle_parts()
        self.sing()
        self.wide()

    def settle_parts(self):
        """A group of parts that found the layout's own group of the same parts stays there: it is not also spread,
        as a merely similar part, over other props (an outline group on the bases of other trees)."""
        t = self.t
        home = {r['source']: t.models_of(r['target']) for r in self.rows
                if r['layer'] == 'part' and r['confidence'] == 'high' and r['target'] in t.leaf}
        drop = [r for r in self.rows if r['layer'] == 'part' and r['confidence'] != 'high' and r['source'] in home
                and not t.models_of(r['target']) <= home[r['source']]]
        for r in drop:
            self.rows.remove(r)
            self.taken_targets.discard(r['target'])
        for r in drop:
            for m in t.models_of(r['target']):
                if not any(o['source'] == r['source'] and m in t.models_of(o['target']) for o in self.rows):
                    self.lit[m].discard(r['source'])

    def sing(self):
        """Share the vendor's voices out over every singing prop, left to right, busiest voice first."""
        rows = sorted(((n, a, why, conf) for a, b, why, conf in self.choir for n in b.names if self.t.props[n].drawn),
                      key=lambda r: self.t.props[r[0]].x)
        voices = sorted({n for a, *_ in self.choir for n in a.sings}, key=lambda n: (-self.uses[n].sec, n))
        used = collections.Counter()
        dull = {'singing', 'bulb', 'face', 'tree', 'chroma', 'singer'}

        def suits(n, s):
            a = {norm(x) for x in self.t.props[n].aliases}
            return 2 * (norm(s) in a or norm(n) == norm(s)) + jac(words(n) - dull, words(s) - dull - set(QUALS))
        told, plain = self.ov.get('voices', {}), suits

        def suits(n, s):
            a = told.get(n) or voice(n) or voice(' '.join(self.t.props[n].aliases))
            b = voice(s)
            return plain(n, s) + (1 if a == b else -1 if a and b else 0) * bool(a)
        rows.sort(key=lambda r: -max(suits(r[0], s) for s in voices))
        for n, a, why, conf in rows:
            s = min(voices, key=lambda s: (-suits(n, s), used[s], voices.index(s)))
            used[s] += 1
            face, track = self.faces[s][0]
            own = self.t.props[n].best_face(face)
            if own != face:
                self.notes.append('"%s" has no face called "%s"; the import uses its own face "%s".' % (n, face, own))
            self.put(n, s, '%s; sings "%s"' % (why, track), conf, 'singer')

    def expand(self, pair):
        """Turn one set-to-set match into mapping rows: whole prop, halves, singles, submodels."""
        sc, a, b, _, why = pair
        v, t, names = self.v, self.t, b.names
        conf = 'high' if sc >= .72 else 'medium' if sc >= .5 else 'low'
        if a.family == 'mover' and a.p[0].channels != b.p[0].channels:
            self.notes.append('Moving heads: "%s" cannot take "%s" as is. The sequence writes raw DMX channels and '
                              'the channel order differs (vendor: %s; layout: %s).' %
                              (b.label, a.label, a.p[0].channels[:70], b.p[0].channels[:70]))
            return
        if a.sings:
            self.choir.append((a, b, why, conf))
            return
        els = sorted(a.els, key=lambda n: -self.uses[n].w)
        whole = [n for n in els if self.is_whole(a, n)]
        full = [n for n in whole if v.models_of(n) >= set(a.names)]
        singles = [n for n in whole if n in v.props and len(a.names) > 1]
        halves = {}
        for n in whole:
            if n in v.leaf and len(v.models_of(n)) < len(a.names):
                for q in sorted(quals(n)):
                    halves.setdefault(q, n)
        pairs = [h for h in (('odd', 'even'), ('left', 'right'), ('outside', 'inside'), ('top', 'bottom'))
                 if h[0] in halves and h[1] in halves]
        half = max(pairs, key=lambda h: self.weight([halves[h[0]], halves[h[1]]])) if pairs else None
        lead = full[0] if full else None
        if len(names) == 1 and singles:
            best = max(singles, key=lambda n: self.uses[n].w * (.5 + .5 * ratio(v.props[n].nodes, b.nodes)))
            if not lead or self.uses[best].w > self.uses[lead].w:
                lead, half = best, None
        tgt = b.group or (names[0] if len(names) == 1 else None)
        if not tgt and b.near and b.near not in self.taken_targets:
            tgt = b.near
        if not tgt and lead and (half or singles):
            self.notes.append('Suggested group: put %s into one group to hold both "%s" and the effects on the single '
                              'props.' % (b.label, lead))
        if half and lead and self.weight(halves.values()) <= .25 * self.weight([lead]):
            half = None
        if lead and tgt:
            self.put(tgt, lead, why, conf, 'prop')
        if half and len(names) > 1:
            mid = sorted(t.props[n].y for n in names)[len(names) // 2]
            for i, n in enumerate(names):
                first = (t.props[n].y >= mid if half[0] == 'top' else
                         i % 2 == 0 if half[0] == 'odd' else i < len(names) / 2 if half[0] == 'left'
                         else i in (0, len(names) - 1))
                q = half[0 if first else 1]
                self.put(n, halves[q], '%s; %s by position' % (why, q), conf, 'half')
        elif lead and not tgt:
            for n in names:
                self.put(n, lead, why + '; no matching group, so one by one', conf, 'prop')
        elif half and not lead:
            self.put(names[0], max((halves[q] for q in half), key=lambda n: self.uses[n].w), why, conf, 'prop')
        loose = [n for n in singles] or ([] if lead or half else whole)
        if loose and not half and (not lead or self.weight(loose) > .3 * self.weight([lead])):
            loose.sort(key=lambda n: min(v.props[m].x for m in v.models_of(n)))
            for i, n in enumerate(names):
                self.put(n, loose[spread(i, len(names), len(loose))], why + '; by position', conf, 'prop')
        sub = [n for n in els if n not in whole]
        self.parts(a, b)
        if not sub and b.subset:                        # borrow submodel effects from a like vendor prop
            c = [p for p in self.pairs if p[2] is b and p[1] is not a and p[3]['family'] == 1
                 and any(not self.is_whole(p[1], n) for n in p[1].els)]
            if c:
                o = max(c, key=lambda p: p[0])[1]
                self.parts(o, b)

    @staticmethod
    def size(lay, st, sub):
        """Share of the prop that a submodel covers."""
        for p in st.p:
            if p.sub_nodes.get(sub):
                return p.sub_nodes[sub] / max(1, p.nodes)
        return 0

    def is_whole(self, st, n):
        """Element that drives entire props rather than some of their submodels."""
        v = self.v
        named = part(n) and part(n) != st.family                 # "ALL ARCHES" is the arches, not the arch part of one
        return n in v.props or n in v.leaf and (v.whole(n) or not named and not quals(n)
                                                and v.models_of(n) >= set(st.names) and n not in st.part_groups)

    def match_parts(self, a, b):
        """Pair the submodels the vendor sequenced with the layout's -> [(score, vendor elements, targets)]."""
        v, t = self.v, self.t
        filler = {'group', 'grp', 'all'}

        def stems(names):
            """The prop's own name without its number: "Spiral X NSR (Tree) 2" -> "spiral x nsr tree"."""
            return sorted({re.sub(r'( \d+)+$', '', norm(n)) for n in names} - {''}, key=len, reverse=True)

        def bare(n, own, names):
            """A group of parts by what it holds: "Spiral X NSR (Tree) - Spiral Big GROUP" -> "spiral big".

            The prop's name is taken off the front as a whole, so a part named with the prop's own words keeps them
            ("Front Spiral", "Green Tree"); only a name that does not start with the prop's falls back to dropping
            the prop's words one by one.
            """
            ws = norm(n).split()
            while ws and ws[0] in filler:
                ws.pop(0)
            for stem in stems(names):
                sw = stem.split()
                if ws[:len(sw)] == sw:
                    rest = [w for w in ws[len(sw):] if w not in filler]
                    if rest:
                        return ' '.join(rest)
            return ' '.join(w for w in norm(n).split() if w.rstrip('s') not in own and w not in filler) or n
        own = words(a.label) | set().union(*[words(n) for n in a.names])
        mine = words(b.label) | set().union(*[words(n) for n in b.names])
        src = collections.defaultdict(list)
        for n in a.els:
            if self.is_whole(a, n):
                continue
            label = n.split('/', 1)[1] if '/' in n else bare(n, own, a.names)
            if not label.lower().startswith('strand'):
                src[norm(label)].append(n)              # same submodel on twin props = one source
        if not src:
            return []
        dst, seen = {}, set()
        for g in sorted(t.leaf, key=len):
            f = frozenset(t.leaf[g])
            if f and not t.whole(g) and t.models_of(g) == set(b.names) and f not in seen:
                dst[g] = [g]
                seen.add(f)
        per = collections.defaultdict(list)
        for m in b.names:
            for s in t.props[m].subs:
                per[s].append('%s/%s' % (m, s))
        for s, l in per.items():
            if frozenset(l) not in seen:
                dst.setdefault(s, l)
        score = []
        vwords = {w for n in a.names for w in norm(n).split() if not w[0].isdigit()} - filler
        for k, sn in src.items():
            for d, tn in dst.items():
                # an alias "Showstopper Spinner/60 Center Rings" names a part of some spinner: it counts only for a
                # vendor prop that shares a word with it (any spinner), not for any prop with a part of that name
                al = {norm(x.split('/', 1)[1]) for m in b.names for x in t.props[m].sub_alias.get(d, [])
                      if '/' in x and vwords & {w for w in norm(x.split('/', 1)[0]).split() if not w[0].isdigit()}}
                if norm(d) in {norm(n) for n in sn}:
                    sc = 1.0
                elif tn == [d]:                         # one of the layout's own groups of parts: by what it holds,
                    sc = part_score(k, bare(d, mine, b.names), al)  # not by the prop's name inside its own name
                else:
                    sc = part_score(k, d, al)
                if k.isdigit() and sc < 1:              # numbered submodels: only size can tell them apart
                    q = ratio(self.size(v, a, sn[0].split('/', 1)[-1]), self.size(t, b, d))
                    sc = .34 + .15 * q if q > .6 else 0
                if sc >= .34:
                    score.append((sc, self.weight(sn), k, d, tn == [d]))
        us, ud, out = set(), set(), []
        for sc, _, k, d, _ in sorted(score, key=lambda r: (-round(r[0], 1), -r[1], not r[4])):
            if k not in us and d not in ud:
                us.add(k)
                ud.add(d)
                out.append((sc, src[k], dst[d]))
        return out

    def landing(self, a, b):
        """Share of the vendor prop's effects that would find a place on this layout prop."""
        loose = sum(self.uses[n].w for n in a.els if not self.is_whole(a, n))
        if not loose:
            return 1.0
        return (a.weight - loose + sum(self.weight(sn) for _, sn, _ in self.match_parts(a, b))) / a.weight

    def parts(self, a, b, spare=False):
        """Submodel to submodel. spare: parts of a vendor prop that has no home, only onto true parts of the prop."""
        def most(x):
            m, _, sub = x.partition('/')
            p = self.t.props.get(m)
            return bool(sub and p and p.sub_nodes.get(sub, 0) >= .9 * max(1, p.nodes))

        def empty(x):
            m, _, sub = x.partition('/')
            return sub in getattr(self.t.props.get(m), 'empty', ())
        for sc, sn, tn in self.match_parts(a, b):
            tn = [x for x in tn if not empty(x) and not (spare and most(x))]
            if not tn:
                continue
            c = 'high' if sc >= .95 else 'medium' if sc >= .5 else 'low'
            sn = sorted(sn, key=lambda n: self.v.props[n.split('/')[0]].x if '/' in n else 0)
            for i, x in enumerate(tn):
                self.put(x, sn[i * len(sn) // len(tn)], 'same submodel' if c == 'high' else 'similar part', c, 'part')


def coverage(pl):
    uses, hit = pl.uses, {r['source'] for r in pl.rows}
    # props carrying the very same effects (left/right twins) count as mapped when one of them is
    ok = {uses[n].sig for n in hit if n in uses}
    got = [n for n in uses if n in hit or uses[n].sig in ok]
    live = pl.t.live()
    once = {u.sig: u.n for u in uses.values()}
    return dict(effects_once=sum(once.values()), effects_once_mapped=sum(n for k, n in once.items() if k in ok),
                effects=sum(u.n for u in uses.values()), effects_mapped=sum(uses[n].n for n in got),
                elements=len(uses), elements_mapped=len(got), props=len(live),
                props_lit=sum(1 for n in live if pl.lit[n]),
                unmapped=[dict(source=n, effects=uses[n].n) for n in sorted(uses, key=lambda n: -uses[n].n) if n not in got],
                dark=[n for n in live if not pl.lit[n]],
                skipped={n: p.skip for n, p in pl.t.props.items() if p.skip})


def report(pl, cov, title):
    o = ['# Mapping summary: ' + title, '',
         '- Vendor effects mapped: %d of %d (%.0f%%)' % (cov['effects_mapped'], cov['effects'],
                                                        100 * cov['effects_mapped'] / max(1, cov['effects'])),
         '- Counting identical left/right twins once: %d of %d (%.0f%%)' % (
             cov['effects_once_mapped'], cov['effects_once'], 100 * cov['effects_once_mapped'] / max(1, cov['effects_once'])),
         '- Vendor elements mapped: %d of %d' % (cov['elements_mapped'], cov['elements']),
         '- Layout props with their own mapping: %d of %d' % (cov['props_lit'], cov['props']),
         '- Mapping rows: %d' % len(pl.rows), '', '## Prop sets', '',
         '| Layout props | Vendor props | Score | Use | Why |', '|---|---|---|---|---|']
    for b in sorted(pl.tsets, key=lambda s: (s.family, s.label)):
        if id(b) in pl.done:
            p, role = pl.done[id(b)]
            o.append('| %s (%d) | %s (%d) | %.2f | %s | %s |' % (
                b.label, len(b.names), p[1].label, len(p[1].names), p[0], role, p[4]))
    o += ['', '## Every row', '', '| Layout target | Vendor source | Effects | Layer | Confidence | Why |',
          '|---|---|---|---|---|---|']
    o += ['| %(target)s | %(source)s | %(effects)d | %(layer)s | %(confidence)s | %(why)s |' % r for r in pl.rows]
    o += ['', '## Vendor effects with no home', ''] + ['- %(source)s: %(effects)d effects' % u for u in cov['unmapped']]
    o += ['', '## Vendor effects left out on purpose', ''] + ['- %s: %d effects' % k for k in cov.get('ignored', {}).items()]
    o += ['', '## Layout props lit only by whole-house effects', ''] + ['- ' + n for n in cov['dark']]
    o += ['', '## Skipped layout props', ''] + ['- %s: %s' % k for k in cov['skipped'].items()]
    o += ['', '## Notes', ''] + ['- ' + n for n in dict.fromkeys(pl.notes)]
    return '\n'.join(o) + '\n'


PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>%s</title><style>:root{color-scheme:light dark}body{font:15px/1.5 system-ui,sans-serif;max-width:1150px;margin:2rem auto;padding:0 1rem}
table{border-collapse:collapse;width:100%%}th,td{text-align:left;padding:.35rem .6rem;border-bottom:1px solid #8884;vertical-align:top}
th{position:sticky;top:0;background:Canvas}input{font:inherit;padding:.4rem .6rem;width:min(26rem,100%%);margin:.5rem 0}
.wrap{overflow-x:auto}</style></head><body><input id="q" placeholder="Filter every table" aria-label="Filter every table">%s
<script>q.oninput=()=>{const v=q.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(v))}</script></body></html>"""


def to_html(md, title):
    """The report's own markdown subset (headings, bullets, tables) as one page."""
    out, mode, e = [], None, html.escape
    for l in md.splitlines() + ['']:
        kind = 'ul' if l.startswith('- ') else 'table' if l.startswith('|') else None
        if mode and kind != mode:
            out.append('</ul>' if mode == 'ul' else '</tbody></table></div>')
        if l.startswith('#'):
            n = len(l) - len(l.lstrip('#'))
            out.append('<h%d>%s</h%d>' % (n, e(l[n + 1:]), n))
        elif kind == 'ul':
            out.append(('<ul>' if mode != 'ul' else '') + '<li>%s</li>' % e(l[2:]))
        elif kind == 'table' and not l.startswith('|---'):
            c = [e(x.strip()) for x in l.strip('|').split('|')]
            out.append('<tr>' + ''.join('<td>%s</td>' % x for x in c) + '</tr>' if mode == 'table' else
                       '<div class="wrap"><table><thead><tr>' + ''.join('<th>%s</th>' % x for x in c) + '</tr></thead><tbody>')
        mode = kind
    return PAGE % (e(title), '\n'.join(out))


def show_settings(layout):
    """Settings for every song on this show: show_mapping.json beside the layout, the same keys as an overrides file."""
    f = os.path.join(os.path.dirname(layout), 'show_mapping.json')
    if not os.path.isfile(f):
        return {}
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def make_plan(xsq, vendor_layout, layout, ov=None):
    """(plan, coverage, timing tracks) for a vendor sequence on a layout. "ov" is the overrides dictionary."""
    ov = {**show_settings(layout), **(ov or {})}
    uses, timing, faces = usage(xsq)
    drop = [n for n in uses if n.split('/')[0] in ov.get('ignore_sources', [])]
    ignored = {n: uses.pop(n).n for n in drop}
    layouts = Layout(vendor_layout), Layout(layout)
    for x in layouts:
        x.adopt()
    for n in faces:                                     # what the vendor mostly uses to sing is a singer
        p = layouts[0].props.get(n)
        if p and p.drawn and p.family not in ('matrix', 'megatree') and uses[n].kinds['Faces'] >= .3 * uses[n].n:
            p.family = 'singer'
    pl = Plan(*layouts, uses, faces, ov)
    pl.house_src = set()
    for d, s in ov.get('rows', {}).items():
        pl.put(d, s, 'override', 'high', 'prop')
    pl.exact()
    if ov.get('movers') == 'straight':
        pl.straight_movers()
    pl.house()
    pl.yard()
    pl.by_name = {n for n in pl.t.props if pl.lit[n]}
    pl.lines()
    pl.sets()
    homed = {x['source'] for x in pl.rows}
    pl.notes = [n for n in pl.notes if not any(n.startswith('Vendor group "%s" spans' % g) for g in homed)]
    for x in pl.rows:
        if x['layer'] == 'house':
            x['on_top'] = pl.on_top(x['source'])
        # one vendor prop (or a part of it) onto a whole group: every prop of the group should show the full effect
        x['spread'] = (x['target'] in pl.t.leaf and x['source'] not in pl.v.leaf
                       and (x['source'] in pl.v.props or x['source'].rpartition('/')[0] in pl.v.props))
    cov = coverage(pl)
    cov['ignored'] = ignored
    for n in uses:
        p = pl.v.props.get(n)
        if p and p.family == 'face part' and n not in homed:
            near = min((q for q in pl.v.props.values() if q.family == 'singer'), default=None,
                       key=lambda q: (q.x - p.x) ** 2 + (q.y - p.y) ** 2)
            pl.notes.append('"%s" is a part of a singing face%s; the layout has no such part, so it is left out.'
                            % (n, ' ("%s")' % near.name if near else ''))
    for n, f in faces.items():
        pl.notes.append('Faces on "%s" use face definition "%s" and timing track "%s".' % (n, *f[0]))
    return pl, cov, timing


# ------------------------------------------------------------------ putting a plan into a sequence
def base(target, lay):
    """The prop or group a target row belongs to."""
    return target if target in lay.leaf or target in lay.props else target.partition('/')[0]


def draw_order(rows, lay):
    """Targets from the top sequencer row down. xLights draws lower rows over higher ones. Every group sits above the
    single props: whole-house groups first, then prop groups, then groups of parts (submodels); then the props.
    "Override" groups and those the vendor drew over the rest go last."""
    house = {r['target']: r.get('on_top') for r in rows if r['layer'] == 'house'}
    lines = {r['target'] for r in rows if r['layer'] == 'line'}

    def rank(name):
        low = lay.over(name) if name in lay.leaf and lay.house_size(name) else None
        if name in house or low is not None:
            return 9 if (house.get(name) if low is None else low) else 0, -len(lay.leaf[name])
        if name in lay.leaf:
            return 1 if lay.whole(name) or name in lines else 2, -len(lay.models_of(name))
        return 3, 0
    return sorted({base(r['target'], lay) for r in rows}, key=lambda n: (rank(n), n))


def settle(names, lay):
    """The same order, with whole-house backgrounds moved to the top and "Override" groups to the bottom."""
    def place(n):
        low = lay.over(n) if n in lay.leaf and lay.house_size(n) else None
        return {True: 1, False: -1, None: 0}[low]
    return sorted(names, key=place)


def fit_render_style(root, targets, singles=()):
    """Effects made for one prop and now on a group ("targets") draw in full on each prop of that group, instead
    of one picture stretched over all of them. Same rule as "Convert Render Style" in the xLights import window.
    Effects now on one prop ("singles") lose "Per Model", which only a group has; the import does that by itself."""
    db, made, n = root.find('EffectDB'), {}, 0
    texts = [e.text or '' for e in db]
    for e in root.find('ElementEffects'):
        alone = e.get('name') in singles
        if e.get('type') == 'timing' or not alone and e.get('name') not in targets:
            continue
        for f in e.iterfind('EffectLayer/Effect'):
            t = texts[int(f.get('ref') or 0)]
            m = re.search(r'(?:^|(?<=,))B_CHOICE_BufferStyle=([^,]*)', t)
            style = m[1] if m else ''
            if not style.startswith('Per Model ') if alone else style not in ('', 'Default', 'Single Line', 'Per Preview'):
                continue
            new = 'B_CHOICE_BufferStyle=' + (style[10:] if alone else 'Per Model ' + (style or 'Default'))
            new = t[:m.start()] + new + t[m.end():] if m else (new + ',' + t).rstrip(',')
            if style == 'Per Preview' and not alone and 'B_CHOICE_PerPreviewCamera=' not in new:
                new += ',B_CHOICE_PerPreviewCamera=2D'
            if new not in made:
                made[new] = str(len(db))
                etree.SubElement(db, 'Effect').text = new
            f.set('ref', made[new])
            n += 1
    return n


def fix_faces(root, lay):
    """Switch Faces effects on single props to a face the prop has. Returns how many were changed."""
    db, made, n = root.find('EffectDB'), {}, 0
    texts = [e.text or '' for e in db]
    for e in root.find('ElementEffects'):
        p = lay.props.get(e.get('name'))
        if not p or not p.drawn:
            continue
        for f in e.iter('Effect'):
            t = texts[int(f.get('ref') or 0)]
            m = re.search(r'(Faces_FaceDefinition=)([^,]*)', t)
            if f.get('name') != 'Faces' or not m or p.best_face(m[2]) == m[2]:
                continue
            new = t[:m.start(2)] + p.best_face(m[2]) + t[m.end(2):]
            if new not in made:                         # effects share settings, so add an entry, never edit one
                made[new] = str(len(db))
                etree.SubElement(db, 'Effect').text = new
            f.set('ref', made[new])
            n += 1
    return n


def face_image(src):
    """A function file name -> bytes (None when absent) over a package or folder."""
    key = lambda p: re.split(r'[\\/]', p)[-1].lower()
    if os.path.isdir(src):
        files = {key(f): os.path.join(d, f) for d, _, fs in os.walk(src) for f in fs}
    else:
        with zipfile.ZipFile(src) as z:
            files = {key(n): n for n in z.namelist() if '__MACOSX' not in n}

    def get(path):
        f = files.get(key(path))
        if not f:
            return None
        if os.path.isdir(src):
            with open(f, 'rb') as h:
                return h.read()
        with zipfile.ZipFile(src) as z:
            return z.read(f)
    return get


def carry_faces(root, lay, vendor_layout, src):
    """Store the vendor's picture faces in the sequence, pictures included, where the layout has no face of that name.
    Without them a screen shows a solid colour. Returns (faces stored, names whose pictures are missing)."""
    db, want = [e.text or '' for e in root.find('EffectDB')], set()
    for e in root.find('ElementEffects'):
        p = lay.props.get(e.get('name'))
        for f in e.iter('Effect') if e.get('type') != 'timing' else ():
            m = re.search(r'Faces_FaceDefinition=([^,]*)', db[int(f.get('ref') or 0)]) if f.get('name') == 'Faces' else None
            if m and m[1] not in ('', 'Default') and not (p and m[1] in p.faces):
                want.add(m[1])
    box = root.find('FaceDefinitions')
    want -= {f.get('Name') for f in box} if box is not None else set()
    if not want:
        return 0, []
    image, done, short = face_image(src), {}, {}
    for f in etree.parse(vendor_layout, PARSER).getroot().iterfind('models/model/faceInfo'):
        name = f.get('Name')
        if name not in want or name in done or f.get('Type') != 'Matrix':
            continue
        pics = {v: image(v) for k, v in f.items() if re.match(r'(Mouth|Eyes)(?!.*-Color$)', k) and v}
        if pics and all(pics.values()):
            done[name] = f, pics
        else:
            short[name] = 1
    if done:
        media = root.find('SequenceMedia')
        if media is None:
            media = etree.Element('SequenceMedia')
            db_at = root.find('EffectDB')
            db_at.addnext(media)
        if box is None:
            box = etree.Element('FaceDefinitions')
            media.addnext(box)                          # xLights reads the pictures first
        have = {i.get('path') for i in media}
        for name, (f, pics) in sorted(done.items()):
            place = {v: 'Faces/%s/%s' % (re.sub(r'[^\w .-]', '_', name), re.split(r'[\\/]', v)[-1]) for v in pics}
            etree.SubElement(box, 'faceInfo', {k: place.get(v, v) for k, v in f.items()})
            for v, data in pics.items():
                if place[v] not in have:
                    have.add(place[v])
                    i = etree.SubElement(media, 'Image', path=place[v])
                    etree.SubElement(i, 'Data').text = base64.b64encode(data).decode()
    return len(done), sorted(set(short) - set(done))


def main():
    sys.stdout.reconfigure(errors='replace')            # prop names may hold characters a console cannot show
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('package')
    ap.add_argument('layout')
    ap.add_argument('--out', required=True)
    ap.add_argument('--overrides', help='JSON file, see SKILL.md')
    ap.add_argument('--sequence', help='part of the .xsq name, when the package holds several')
    a = ap.parse_args()
    lay = os.path.join(a.layout, 'xlights_rgbeffects.xml') if os.path.isdir(a.layout) else a.layout
    if not os.path.isfile(lay):
        sys.exit('no layout at %s; give your xLights show folder' % lay)
    ov = {}
    if a.overrides:
        with open(a.overrides, encoding='utf-8') as f:
            ov = json.load(f)
    with tempfile.TemporaryDirectory() as tmp:
        xsq, vl = unpack(a.package, tmp, a.sequence)
        pl, cov, timing = make_plan(xsq, vl, lay, ov)
    os.makedirs(a.out, exist_ok=True)
    title = os.path.splitext(os.path.basename(xsq))[0]
    with open(os.path.join(a.out, 'mapping.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(title=title, rows=pl.rows, coverage=cov, timing=timing, notes=list(dict.fromkeys(pl.notes))), f, indent=1)
    with open(os.path.join(a.out, 'mapping.md'), 'w', encoding='utf-8') as f:
        f.write(report(pl, cov, title))
    with open(os.path.join(a.out, 'mapping.html'), 'w', encoding='utf-8') as f:
        f.write(to_html(report(pl, cov, title), 'Mapping summary: ' + title))
    print('%s: %d rows, %d/%d effects, %d/%d props lit' % (
        title, len(pl.rows), cov['effects_mapped'], cov['effects'], cov['props_lit'], cov['props']))


if __name__ == '__main__':
    main()
