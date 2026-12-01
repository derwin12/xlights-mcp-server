"""Shared pixel art and timing for Luke Combs 'Fast Car' (live video) stories.

The live video is one man and a guitar on a stadium stage (blue / purple light, amber spots), so the stories come from
the lyrics: the plan to get out, the fast car, speed, city lights, his arm round her shoulder, belonging; her checkout
job, the shelter, the house in the suburbs, the bar, the bills; flying away. Colour story: stage blue / purple with
amber, Christmas red / green in the choruses.

`choruses(s)` gives each chorus's hook times. For the generic prop scripts copied from Opalite (star, poles, spheres,
tree layers) the keys keep Opalite's names: lightning = 'speed', onyx = 'city', sky1 = 'lights', opal1 = 'belonged',
sky2 / opal2 = the last 'feeling' of the chorus, sunshine / sleepless = None.
"""

PAL = {"R": (230, 20, 30), "r": (140, 0, 10), "P": (255, 140, 160), "G": (20, 190, 50), "g": (0, 110, 30),
       "Y": (255, 210, 40), "y": (200, 120, 0), "W": (255, 255, 255), "w": (190, 210, 255), "B": (120, 75, 35),
       "b": (70, 40, 20), "O": (255, 140, 20), "C": (255, 215, 180), "c": (220, 160, 130), "N": (40, 60, 200),
       "n": (20, 30, 90), "K": (30, 30, 40), "S": (160, 160, 170), "s": (95, 95, 105), "H": (250, 205, 90),
       "U": (60, 140, 255), "u": (150, 200, 255), "V": (130, 50, 230), "v": (70, 30, 130), "D": (70, 45, 30),
       "T": (32, 200, 200)}

BLUE, PURPLE, AMBER, ICE = (48, 64, 255), (128, 48, 255), (255, 160, 32), (160, 192, 255)
RED, GREEN, WHITE, GOLD = (255, 16, 16), (20, 210, 60), (255, 255, 255), (255, 200, 40)
NIGHT = (4, 6, 26)
# names the copied Opalite prop scripts expect
TEAL, PINK, LAV, AQUA = BLUE, AMBER, PURPLE, ICE
OPAL = (BLUE, AMBER, PURPLE, ICE, WHITE)

ART = {
    "car_side": """
.....NNNNNNNN.........
....NuuuNuuuuN........
...NuuuuNuuuuuN.......
RNNNNNNNNNNNNNNNNNNNNY
RNNNNNNNNNNNNNNNNNNNNY
NNNNNNNNNNNNNNNNNNNNNN
.NNKKNNNNNNNNNNNKKNNN.
...KK...........KK....""",
    "car_back": """
..NNNNNNNNN..
.NuuuuuuuuuN.
NNNNNNNNNNNNN
RRNNNNNNNNNRR
NNNNSSSSSNNNN
NNNNNNNNNNNNN
KK.........KK""",
    "car_s": """
..NNNN..
.NuuuuN.
NNNNNNNY
.K....K.""",
    "skyline": """
.......Y...................
......sss.......s..........
......sYs......sss.....s...
..s...sss......sYs....sss..
.sss..sYs..s...sss....sYs..
.sYs..sss.sss..sYs.s..sss..
.sss..sYs.sYs..sss.ss.sYs.s
ssYssssssssssssYsssYssssssY
sssssYsssssYssssssssssYssss
sYssssssYsssssssYssssssssss""",
    "skyline_s": """
..s......s...
.sYs..s.sYs..
.sss.sss.sss.
.sYs.sYs.sYs.
sssssssssssss""",
    "traffic": """
.KKKKK.
KKrrrKK
KrrrrrK
KKrrrKK
KKKKKKK
KKbbbKK
KbbbbbK
KKbbbKK
KKKKKKK
KKgggKK
KgggggK
KKgggKK
.KKKKK.
...S...
...S...
...S...
...S...
...S...
..SSS..""",
    "pump": """
SSSSSSS.
SWWWWWS.
SwNNNwS.
SWWWWWS.
SRRRRRSK
SRRRRRS.K
SRRRRRS.K
SRRRRRS.K
SSSSSSS.K
.SSSSS..""",
    "house": """
.....RRRR.....
...RRRRRRRR...
.RRRRRRRRRRRR.
RRRRRRRRRRRRRR
.WWWWWWWWWWWW.
.WYYWWBBWWYYW.
.WYYWWBBWWYYW.
.WWWWWBBWWWWW.
W.W.W.W.W.W.W.
WWWWWWWWWWWWWW""",
    "store": """
NNNNNNNNNNNNNNNN
NWWWWWWWWWWWWWWN
NNNNNNNNNNNNNNNN
SuuuuuuSSuuuuuuS
SuuuuuuSSuuuuuuS
SuuuuuuSSuuuuuuS
SSSSSSSSSSSSSSSS""",
    "register": """
.SSSSSS.
.SNNNNS.
.SSSSSS.
SSSSSSSS
SWSWSWSS
SSSSSSSS
SSSSSSSS""",
    "beer": """
WWW.
YYYS
YYY.S
YYYS
YYY.""",
    "plane": """
....W......
....WW.....
WWWWWWWWWWR
....WW.....
....W......""",
    "plane_up": """
..W..
..W..
.WWW.
WWWWW
..W..
..W..
.WWW.
..R..""",
    "heart": """
.RR.RR.
RPRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "heart_s": """
RR.RR
RRRRR
.RRR.
..R..""",
    "star_s": """
..Y..
.YWY.
YYYYY
.YYY.
.Y.Y.""",
    "moon_s": """
.WW.
WW..
Ww..
WW..
.WW.""",
    "map": """
HHHHHHHHH
HBBHHHHHH
HHHBHHHHH
HHHHBBBHH
HHHHHHHRH
HHHHHHHHH""",
    "dollar": """
.G.
GGG
G..
GGG
..G
GGG
.G.""",
    "guitar": """
.......BB
......BB.
.....BB..
....BB...
.OOBB....
OOOOO....
OKOOO....
OOOOO....
.OOO.....""",
    "him": """
..VVVVVV....
.VVVVVVVVV..
..DCCCCD....
..CKCCKC....
..DDDDDD....
...DDDD.....
....CC......
..KKKKKK....
.KKKKKKKK...
CKKKKKKKKC..
C.KKKKKK.C..
..KKKKKK....
..NN..NN....
..NN..NN....
..NN..NN....
..KK..KK....""",
    "her": """
...HHHHH....
..HHHHHHH...
..HCCCCCH...
..HKCCKCH...
..HCCCCCH...
..H.CcC.H...
.....CC.....
...RRRRRR...
..RRRRRRRR..
.CRRRRRRRRC.
.C.RRRRRR.C.
...RRRRRR...
...NN..NN...
...NN..NN...
...NN..NN...
...KK..KK...""",
}


def art(s, name, scale=1):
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
    """Per chorus ('So I remember when we were driving ...'): a, z and the hook times."""
    c = s.cues
    out = []
    for r in times(s, "remember"):
        if r < 90:
            continue
        drive = times(s, "driving", r, r + 4)
        speed = times(s, "speed", r, r + 8)
        city = times(s, "city", r, r + 12) or [t - 0.5 for t in times(s, "lights", r, r + 12)]
        bel = times(s, "belong", r, r + 20)
        feel = times(s, "feel", r, r + 26)
        if not (drive and speed and city and bel and feel):
            continue
        z = feel[-1] + 5.0
        out.append(dict(a=r - 0.6, z=z, driving=drive[0], speed=speed[0], city=city[0],
                        lights=c.w("lights", city[0] - 0.1), belong=bel[0], last=feel[-1],
                        lightning=speed[0], onyx=city[0], sky1=c.w("lights", city[0] - 0.1), opal1=bel[0],
                        sky2=feel[-1], opal2=feel[-1] + 1.2, sunshine=None, sleepless=None))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]
