"""Rescue-team pixel art for the PAW Patrol Theme (paw_*.py stories): letters map onto PAL in paw_common.py.

Original art only - generic rescue objects (round job emblems, rescue vehicles, a lookout tower, bones, paw prints),
never the show's characters or logo; no faces / body parts on the props.
Never pure black (an unlit LED): tyres and outlines are dark slate (K).
"""

# round rescue emblem (original art, not a show logo): F = fill colour, y = rim; the 7x7 emblem at rows 3-9, cols 3-9
SHIELD = """
....yyyyy....
..yyFFFFFyy..
.yFFFFFFFFFy.
.yFFFFFFFFFy.
yFFFFFFFFFFFy
yFFFFFFFFFFFy
yFFFFFFFFFFFy
yFFFFFFFFFFFy
yFFFFFFFFFFFy
.yFFFFFFFFFy.
.yFFFFFFFFFy.
..yyFFFFFyy..
....yyyyy....
"""

EMBLEMS = {
    "paw": """
.WW.WW.
.WW.WW.
W.....W
..WWW..
.WWWWW.
.WWWWW.
..W.W..
""",
    "flame": """
...F...
..FF...
..FYF..
.FYYF..
.FYWYF.
FYWWYF.
.FFFFF.
""",
    "star": """
...Y...
...Y...
YYYYYYY
.YYYYY.
..YYY..
.YY.YY.
.Y...Y.
""",
    "shovel": """
......t
.....t.
....t..
.wwt...
wwww...
wwww...
.ww....
""",
    "leaf": """
....WW.
..WWWW.
.WWWWW.
.WWWW..
.WWW...
W......
.......
""",
    "wings": """
.......
W.....W
WW...WW
WWW.WWW
.WWWWW.
..WWW..
...W...
""",
    "anchor": """
...W...
..W.W..
...W...
WWWWWWW
...W...
W..W..W
.WWWWW.
""",
}

# emblem name -> (fill letter, rim letter, emblem): one rescue job per colour
BADGES = {
    "badge_paw": ("S", "W", "paw"),          # the team: a paw print in a sky-blue roundel
    "badge_fire": ("R", "y", "flame"),
    "badge_police": ("B", "y", "star"),
    "badge_dig": ("Y", "o", "shovel"),
    "badge_eco": ("G", "y", "leaf"),
    "badge_air": ("P", "y", "wings"),
    "badge_sea": ("O", "y", "anchor"),
}


def _badge(fill, rim, emblem):
    rows = [list(r) for r in SHIELD.strip("\n").splitlines()]
    for y, r in enumerate(rows):
        rows[y] = [fill if ch == "F" else rim if ch == "y" else ch for ch in r]
    em = [r for r in EMBLEMS[emblem].strip("\n").splitlines()]
    for y, r in enumerate(em):
        for x, ch in enumerate(r):
            if ch != ".":
                rows[3 + y][3 + x] = ch
    return "\n" + "\n".join("".join(r) for r in rows) + "\n"


ART = {
    "paw": """
..WW.WW..
..WW.WW..
WW.....WW
WW.WWW.WW
..WWWWW..
.WWWWWWW.
.WWWWWWW.
..WW.WW..
""",
    "bone": """
.CC......CC.
CCCCCCCCCCCC
CCCCCCCCCCCC
.CC......CC.
""",
    "firetruck": """
.........wwwwwwww.....
......wwwwwwwwwwww....
RRRRRRRRRRRRRRRRSSSR..
RRRRRRRRRRRRRRRRSSSRR.
RRRRWRRRWRRRWRRRRRRRRR
RRRRRRRRRRRRRRRRRRRRRY
rrrrrrrrrrrrrrrrrrrrrr
..KKK..........KKK....
..KwK..........KwK....
..KKK..........KKK....
""",
    "policecar": """
.........RB.........
......BBBBBBBB......
.....BSSSBBSSSB.....
BBBBBBBBBBBBBBBBBBBB
BWWWWBBBBBBBBBBWWWWY
BBBBBBBBBBBBBBBBBBBB
bbbbbbbbbbbbbbbbbbbb
..KKK..........KKK..
..KwK..........KwK..
""",
    "copter": """
wwwwwwwwwwwwwwwww...
........w...........
......PPPPPP........
.....PSSSPPPPP......
....PSSSSPPPPPPPPPPP
....PPPPPPPPPPPP..PP
.....PPPPPPPPP......
.......w....w.......
.....wwwwwwwwww.....
""",
    "dozer": """
.......YYYY.........
.......YSSY.........
.......YSSY.........
..YYYYYYYYYYYYY.....
..YYYYYYYYYYYYY....o
..YYYYYYYYYYYYY...oo
.KKKKKKKKKKKKKKK.ooo
KwKwKwKwKwKwKwKwKooo
.KKKKKKKKKKKKKKK....
""",
    "hovercraft": """
.......OOOO.........
......OSSSSO........
..OOOOOOOOOOOOOO....
.OOOOOOOOOOOOOOOOO..
OOOOOOOOOOOOOOOOOOOO
.KKKKKKKKKKKKKKKKKK.
..MMMMMMMMMMMMMMMM..
""",
    "lookout": """
.....YY.....
......Y.....
...wwwwww...
.wwwwwwwwww.
wSSSSSSSSSSw
wSSSSSSSSSSw
wSSSSSSSSSSw
.wwwwwwwwww.
..BBBBBBBB..
...WWWWWW...
...WWWWWW...
...WWBBWW...
...WWBBWW...
...WWWWWW...
...WWWWWW...
...WWWWWW...
..WWWWWWWW..
..WWWWWWWW..
.WWWWWWWWWW.
WWWWWWWWWWWW
""",
    "pupbowl": """
..CCCCCCCC..
.CtCtCCtCtC.
RRRRRRRRRRRR
.RRRRRRRRRR.
..RRRRRRRR..
""",
    "sun": """
...Y..Y...
.Y.YYYY.Y.
..YYYYYY..
YYYYYYYYYY
.YYYYYYYY.
YYYYYYYYYY
..YYYYYY..
.Y.YYYY.Y.
...Y..Y...
""",
    "wave": """
..MM......MM......
.MSSM....MSSM....M
MSSSSMMMMSSSSMMMMS
SSSSSSSSSSSSSSSSSS
""",
    "rock": """
....oooo....
..ooTTTToo..
.oTTTTTTTTo.
oTTTTTTTTTTo
oooooooooooo
""",
    "egg": """
..MM..
.MMMM.
MMSMMM
MMMMSM
.MMMM.
""",
    "megaphone": """
.......Y
.....YYY
RRRRYYYY
RRRRYYYY
.....YYY
.......Y
""",
    "heart": """
.PP.PP.
PPPPPPP
PPPPPPP
.PPPPP.
..PPP..
...P...
""",
}

for _name, (_f, _r, _e) in BADGES.items():
    ART[_name] = _badge(_f, _r, _e)

PUP_BADGES = ["badge_police", "badge_fire", "badge_dig", "badge_eco", "badge_sea", "badge_air"]
VEHICLES = ["policecar", "firetruck", "dozer", "copter", "hovercraft"]
