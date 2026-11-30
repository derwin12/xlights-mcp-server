"""Shared pixel art and timing for the Taylor Swift 'Opalite' stories (trees, windows, seeds, minis, 2R, columns).

All pictures are drawn pixel art (no emoji faces). Sprites are ASCII maps, one character = one LED. The music video
is a retro TV-commercial world: an 'Opalite' spray-bottle infomercial on an old TV, a pet rock on a pedestal in the
clouds, a living room at night, a cocktail bar, a pool table, a Christmas party, a dance contest in teal tracksuits in
front of a tinsel curtain, and a talk show. Colour story: opal teal / aqua / pink / lavender with Christmas red/green.

Each chorus runs: 'dancing through lightning strikes' ... 'onyx night' ... 'sky' 'opalite' ... 'sunshine' ... 'sky'
'opalite'; `choruses(s)` returns those hook times per chorus.
"""

PAL = {"R": (230, 20, 30), "r": (140, 0, 10), "P": (255, 96, 176), "p": (150, 40, 100), "G": (20, 190, 50),
       "g": (0, 110, 30), "Y": (255, 210, 40), "y": (200, 120, 0), "W": (255, 255, 255), "w": (160, 255, 240),
       "T": (32, 224, 208), "t": (0, 120, 120), "L": (176, 128, 255), "l": (90, 60, 160), "B": (120, 75, 35),
       "b": (70, 40, 20), "O": (255, 120, 0), "C": (255, 215, 180), "c": (220, 160, 130), "N": (40, 60, 170),
       "n": (20, 30, 90), "K": (30, 30, 40), "S": (160, 160, 170), "s": (95, 95, 105), "H": (250, 205, 90),
       "h": (190, 135, 45), "U": (60, 140, 255), "u": (150, 200, 255)}

TEAL, AQUA, PINK, LAV = (32, 224, 208), (160, 255, 240), (255, 96, 176), (176, 128, 255)
RED, GREEN, WHITE, GOLD = (255, 20, 30), (20, 210, 60), (255, 255, 255), (255, 200, 40)
NIGHT, PLUM, SKY = (6, 8, 30), (30, 10, 40), (40, 90, 170)
OPAL = (TEAL, PINK, LAV, AQUA, WHITE)

ART = {
    # ------------------------------------------------------------ gems and weather
    "opal": """
....wTTTw....
..wTTPPLLTw..
.wTPPPLLLTTw.
wTTPPLLWLTTTw
TTPPLLWWLTTPT
TPPLLTTLLTPPT
TPLLTTTTTPPLT
TLLTTPPTTPLLT
TTTTPPPPTLLTT
wTTPPLLPPLLTw
.wTPLLTTPLTw.
..wTTLLTTTw..
....wTTTw....""",
    "opal_s": """
.wTTw.
wTPLTw
TPLWPT
wLTPTw
.wTTw.""",
    "bolt": """
....YYYY.
...YYYW..
...YWY...
..YWY....
..YWWWYY.
.YYYWWY..
....YWY..
...YWY...
...YW....
..YWWYY..
..YYWY...
....YY...
...YY....
...Y.....
..Y......""",
    "bolt_s": """
..YY
.YW.
YWWY
.WY.
YY..
Y...""",
    "moon": """
...WWW...
.WWwW....
WWww.....
WWw......
WWw......
WWw......
WWww.....
.WWwW....
...WWW...""",
    "moon_s": """
.WW.
WW..
Ww..
WW..
.WW.""",
    "sun": """
Y....Y....Y
.Y...Y...Y.
..YYYYYYY..
..YOOOOOY..
YYYOOWOOYYY
..YOOOOOY..
..YYYYYYY..
.Y...Y...Y.
Y....Y....Y""",
    "sun_s": """
Y..Y..Y
.YYYYY.
.YOOOY.
YYOWOYY
.YOOOY.
.YYYYY.
Y..Y..Y""",
    "cloud": """
...www...
.wwWWWww.
wWWWWWWWw
.wwwwwww.""",
    "storm": """
....sss....
..ssSSSss..
.sSSSSSSSs.
sSSSSSSSSSs
.sssssssss.""",
    "drop": """
u
U""",
    "star_s": """
..Y..
.YWY.
YYYYY
.YYY.
.Y.Y.""",
    "heart_s": """
PP.PP
PPPPP
.PPP.
..P..""",
    "note": """
..WW
..WW
..W.
..W.
WWW.
WWW.""",
    # ------------------------------------------------------------ the infomercial
    "tv": """
SSSSSSSSSSSSS
SnnnnnnnnnnSS
SnnnnnnnnnnSs
SnnnnnnnnnnSS
SnnnnnnnnnnSs
SnnnnnnnnnnSS
SnnnnnnnnnnSs
SnnnnnnnnnnSS
SSSSSSSSSSSSS
SsSsSsSSSSRSS
SSSSSSSSSSSSS""",
    "bottle_s": """
TTT.
.TTT
.WW.
WOOW
WPPW
WOOW
WWWW""",
    "bottle": """
TTTTT..
..TTTT.
..T..T.
..WW...
.WWWW..
WWWWWW.
WOOOOW.
WOPPOW.
WOPPOW.
WOOOOW.
WWWWWW.
WWWWWW.
.WWWW..""",
    "spray": """
.w.w
w.w.
.w.w
w...""",
    # ------------------------------------------------------------ pet rock in the clouds
    "rock": """
...SSSSS...
.SSSsSSSSS.
SSWWSSSWWSS
SSWKSSSKWSS
SSSSSSSSSsS
sSSSsSSSSSs
.sssssssss.""",
    "rock_opal": """
...TTPPL...
.TPPLLTTPT.
TTWWLTTWWPT
PLWKTTPKWLT
TTPPLLTTPLT
LTTPPLLTTPT
.TTLLPPTTT.""",
    "santa_hat": """
.......W
.....RR.
...RRRR.
..RRRRR.
WWWWWWWW""",
    "cactus": """
..G..
G.G..
GGG.G
..GGG
..G..
OOOOO
.OOO.
.OOO.""",
    "pedestal": """
WWWWWWWWWWW
.wwwwwwwww.
..WwWwWwW..
..WwWwWwW..
..WwWwWwW..
..WwWwWwW..
..WwWwWwW..
.wwwwwwwww.
WWWWWWWWWWW""",
    # ------------------------------------------------------------ living room
    "couch": """
..PPPPPPPPPPPPPPPP..
.PpPPPPPPPPPPPPPPpP.
PPpCCCCCCPCCCCCCpPPP
PPpCCCCCCPCCCCCCpPPP
PPPPPPPPPPPPPPPPPPPP
PpppppppppppppppppPP
.b................b.""",
    "lamp": """
.HHH.
HHHHH
HHHHH
..s..
..s..
..s..
..s..
.sss.""",
    "xtree": """
....Y....
....G....
...GGG...
..GRGGG..
...GGG...
..GGGYG..
.GGPGGGG.
..GGGGG..
.GGGGGRG.
GGYGGGGPG
....B....
...BBB...""",
    "xtree_lit": """
....Y....
....G....
...GWG...
..GRGPG..
...GTG...
..WGGYG..
.GTPGRGW.
..GYGTG..
.PGGWGRG.
GGYGTGWPG
....B....
...BBB...""",
    # ------------------------------------------------------------ dance contest (12 x 18)
    "dancer_a": """
....bbbb....
...bbbbbb...
...bCCCCb...
...bKCKCb...
...bCCCCb...
....CccC....
.....CC.....
...TTTTTT...
..TTTWWTTT..
.CTTTTTTTTC.
.C.TTTTTT.C.
...TTTTTT...
...TTTTTT...
...TT..TT...
...TT..TT...
...TT..TT...
...TT..TT...
...WW..WW...""",
    "dancer_a_up": """
.C..bbbb..C.
.T.bbbbbb.T.
.T.bCCCCb.T.
.TTbKCKCbTT.
..TbCCCCbT..
...TCccCT...
....TCCT....
...TTTTTT...
...TTWWTT...
...TTTTTT...
...TTTTTT...
...TTTTTT...
...TTTTTT...
..TT....TT..
..TT....TT..
.TT......TT.
.TT......TT.
.WW......WW.""",
    "dancer_b": """
....HHHH....
...HHHHHH...
...HCCCCH...
...HKCKCH...
...HCCCCH...
....CccC....
.....CC.....
...TTTTTT...
..TTTWWTTT..
.CTTTTTTTTC.
.C.TTTTTT.C.
...TTTTTT...
...TTTTTT...
...TT..TT...
...TT..TT...
...TT..TT...
...TT..TT...
...WW..WW...""",
    "dancer_b_up": """
.C..HHHH..C.
.T.HHHHHH.T.
.T.HCCCCH.T.
.TTHKCKCHTT.
..THCCCCHT..
...TCccCT...
....TCCT....
...TTTTTT...
...TTWWTT...
...TTTTTT...
...TTTTTT...
...TTTTTT...
...TTTTTT...
..TT....TT..
..TT....TT..
.TT......TT.
.TT......TT.
.WW......WW.""",
    "dancer_a_kick": """
....bbbb....
...bbbbbb...
...bCCCCb...
...bKCKCb...
...bCCCCb...
....CccC..C.
.....CC..T..
...TTTTTT...
..TTTWWTT...
.CTTTTTTT...
.C.TTTTTT...
...TTTTTT...
...TTTTTT...
...TT..TT...
...TT...TT..
...TT....TT.
...TT.....TT
...WW......W""",
    "dancer_b_kick": """
....HHHH....
...HHHHHH...
...HCCCCH...
...HKCKCH...
...HCCCCH...
.C..CccC....
..T..CC.....
...TTTTTT...
...TTWWTTT..
...TTTTTTTC.
...TTTTTT.C.
...TTTTTT...
...TTTTTT...
...TT..TT...
..TT...TT...
.TT....TT...
TT.....TT...
W......WW...""",
    "trophy": """
YYYYYYY
YWYYYYY
.YYYYY.
..YYY..
...Y...
..yyy..
.YYYYY.""",
    # ------------------------------------------------------------ bar, pool, party, talk show
    "martini": """
PPPPPPP
.PPGPP.
..PPP..
...W...
...W...
...W...
.WWWWW.""",
    "tumbler": """
w...w
wOOOw
wOYOw
wOOOw
wwwww""",
    "gift": """
..Y.Y..
...Y...
RRRYRRR
RRRYRRR
YYYYYYY
RRRYRRR
RRRYRRR""",
    "gift_g": """
..W.W..
...W...
GGGWGGG
GGGWGGG
WWWWWWW
GGGWGGG
GGGWGGG""",
    "mic": """
.SS.
SssS
SssS
.SS.
..s.
..s.
..s.
.sss.""",
    "car": """
......SSSSSSSSSS.......
.....SuuHHuSbbuuS......
....SNuuHHuSbbuuNS.....
NNNNNNNNNNNNNNNNNNNNNNS
RNNNNNNNNNNNNNNNNNNNNNY
SSSSSSSSSSSSSSSSSSSSSSS
NNNNNNNNNNNNNNNNNNNNNNN
..NssN..........NssN...
...ss............ss....""",
}


def art(s, name, scale=1):
    """Embed sprite `name` (ASCII map above) as a picture; `scale` doubles pixels."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"{name}{scale}", w * scale, h * scale, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.startswith(prefix) and t0 <= t < t1]


def choruses(s):
    """Per chorus: dict of hook times (start/end of the run plus dancing, lightning, onyx, sky1, opal1, sunshine,
    sky2, opal2). A chorus starts about 4 s before 'dancing' and ends after its second 'opalite'."""
    c = s.cues
    out = []
    for d in times(s, "dancing"):
        ops = times(s, "opalite", d, d + 30)
        sk = times(s, "sky", d, d + 30)
        if len(ops) < 2:
            continue
        h = dict(a=d - 4.0, dancing=d, lightning=c.w("lightning", d), onyx=c.w("onyx", d), sky1=sk[0],
                 opal1=ops[0], sky2=sk[1], opal2=ops[1], z=c.w_end("opalite", ops[1]) + 0.8)
        sun = times(s, "sunshine", d, ops[1])
        h["sunshine"] = sun[0] if sun else None
        sl = times(s, "sleepless", d, ops[0])
        h["sleepless"] = sl[0] if sl else None
        out.append(h)
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]
