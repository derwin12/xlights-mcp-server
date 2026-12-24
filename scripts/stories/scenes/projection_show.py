"""Projection backdrops for the show playlist: one player, a plan per song (user 2026-12-23).

    python projection_show.py KEY stills OUT.png [t1,t2,..]      python projection_show.py KEY video OUT.mp4
    python projection_show.py KEY make                           into Projection/For FPP under the media file's own name

A plan is a list of (start, wall, roof, pair, row, how): a background for the siding and one for the roof, a character for the two
wide pieces of siding and one for the row on the roof, and how the row moves (hop, parade, swim, sway). Cues are words: when one is
sung its picture pops up on the siding. Plans and cues: projection_plans.py; characters: projection_cast.py.
"""
from projection_kit import *  # noqa: F403
import projection_cast as C
import projection_cast3 as C3
from projection_plans import SONGS

for _n in dir(C3):                                                 # the newer characters join the older ones
    if not _n.startswith('_') and getattr(getattr(C3, _n), '__module__', '') == C3.__name__:
        setattr(C, _n, getattr(C3, _n))
D.audio = C.REAL_AUDIO
KEY = sys.argv[1]
P = SONGS[KEY]
FPP = Path("E:/2023/ShowFolder3D/Projection/For FPP")


def load():
    D.XSQ, D.SECS = SHOW / f"{P['seq']}.xsq", float(P["secs"])     # a full path in seq wins over the show folder
    media = P["media"]
    D.WORK = Path("F:/ShowFolderAI/SongWork/Projection-Playlist") / KEY
    if P.get("words"):                                               # no sequence at hand: audio and heard words only
        return load_bare()
    if P.get("audio") == "*":                                        # the player's copy has another name: take the sequence's own audio
        media = ET.parse(D.XSQ).getroot().find("head").findtext("mediaFile").replace("\\", "/").split("/")[-1]
    D.MP3 = P["audio"] if ":/" in P.get("audio", "") else next(str(f) for d in ("Audio", "Videos", ".") for f in [SHOW / d / media, *(SHOW / d).glob("*/" + media.replace("[", "[[]"))] if f.exists())
    D.WORK = Path("F:/ShowFolderAI/SongWork/Projection-Playlist") / KEY
    tr = {e.get("name"): [[(int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000, html.unescape(x.get("label") or "").lower()) for x in lay]
                          for lay in e.findall("EffectLayer")]
          for e in ET.parse(D.XSQ).getroot().find("ElementEffects") if e.get("type") == "timing"}
    if P.get("beats") == "audio":                                    # no usable beat track: heard in the music, once
        f = D.WORK / "beats.npy"
        if not f.exists():
            import subprocess
            import librosa
            D.WORK.mkdir(parents=True, exist_ok=True)
            pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(D.MP3), "-vn", "-ac", "1", "-ar", "22050", "-f", "f32le", "-"], capture_output=True).stdout
            np.save(f, librosa.beat.beat_track(y=np.frombuffer(pcm, np.float32), sr=22050, units="time")[1])
        b = list(np.load(f))
    else:
        b = [v[0] for v in tr[P.get("beats", "Beats")][0]]
    b = [v for i, v in enumerate(b) if i == 0 or v - b[i - 1] > 0.12]
    if P.get("beat"):                                                # no beat track: a steady slow count
        b = list(np.arange(0.0, D.SECS, P["beat"]))
    while np.median(np.diff(b)) < 0.42:                              # hop at a walking pace
        b = b[::2]
    words = []
    for name in P.get("lyrics", []):
        words += [(a, z, re.sub("[^a-z]", "", w)) for a, z, w in tr[name][1]]
    SONG.update(beats=np.array(b), bars=np.array(b[::4]), words=sorted(words))
    D.BEATS = SONG["beats"]



def load_bare():
    """Beats from the audio, words from a word list."""
    import json
    D.MP3, f = P["audio"], D.WORK / "beats.npy"
    if not f.exists():
        import librosa
        D.WORK.mkdir(parents=True, exist_ok=True)
        y, sr = librosa.load(D.MP3, sr=None)
        np.save(f, librosa.beat.beat_track(y=y, sr=sr, units="time")[1])
    b = list(np.load(f))
    while np.median(np.diff(b)) < 0.42:
        b = b[::2]
    d = json.loads(Path(P["words"]).read_text(encoding="utf-8"))
    d = d.get("words") if isinstance(d, dict) else [w for s in d for w in s["words"]] if isinstance(d[0], dict) and "words" in d[0] else d
    get = lambda w, *n: next(w[k] for k in n if k in w)                                                          # noqa: E731
    words = [(get(w, "start", "s"), get(w, "end", "e"), re.sub("[^a-z]", "", get(w, "word", "w", "text").lower())) if isinstance(w, dict)
             else (*[v for v in w if not isinstance(v, str)][:2], re.sub("[^a-z]", "", next(v for v in w if isinstance(v, str)).lower())) for w in d]
    SONG.update(beats=np.array(b), bars=np.array(b[::4]), words=sorted(words))
    D.BEATS = SONG["beats"]


load()
BEATS = SONG["beats"]
COLS = P["cols"]
D.LUTS["song"] = D.lut(COLS + COLS[:1])
CUES = []                                                            # (start, end, picture), never two at once
for w, pic in P.get("cues", {}).items():
    CUES += [(float(s), pic) for s in (said(w[:-1]) if w.endswith("*") else [a for a, _, v in SONG["words"] if v == w])]
CUES = sorted(CUES + [(s, pic) for s, pic in P.get("pops", [])], key=lambda c: c[0])
CUES = [(s, min(s + 1.9, CUES[i + 1][0] if i + 1 < len(CUES) else 1e9), pic) for i, (s, pic) in enumerate(CUES)]
CUES = [c for c in CUES if c[1] - c[0] > 0.35]
STARTS = [p[0] for p in P["plan"]] + [D.SECS]


def step(t):
    d, k = since(t, BEATS)
    gap = BEATS[min(len(BEATS) - 1, k + 1)] - BEATS[max(0, k)] if k >= 0 else 1.0
    return min(1.0, d / max(0.3, min(0.7, gap))), max(0, k)


def cast(im, name, x, y, h, t, k, f):
    """One character; it grows in at the start of its scene."""
    if f > 0.02:
        getattr(C, name)(im, x, y, h * f, t, k)


def scene(t, n):
    s, wall, roof, pair, row, how = P["plan"][n]
    e = STARTS[n + 1]
    h = getattr(C, "w_" + wall)(t, COLS).astype(np.float32)
    h[HS:] = getattr(C, "r_" + roof)(t, COLS)[-(HH - HS):]
    im = up(np.clip(h, 0, 1).astype(np.float32))
    over = getattr(C, "o_" + wall, None)
    if over:
        over(im, t, COLS)
    if P.get("rain"):
        for i in range(12):
            q = (i * 0.618 + t * (0.16 + 0.05 * (i % 3))) % 1
            x, y = -44 + 38 * ((i * 5) % 12) + 4 * math.sin(t + i), 222 - 112 * q
            (C.taco if P["rain"] == "taco" else C.flower)(im, x, y - 7, 15 if P["rain"] == "taco" else 9, t, i)
    b, k = step(t)
    hop, side = math.sin(math.pi * b), (1 if k % 2 else -1)
    grow = lambda i: ease((t - s - 0.12 * i) / 0.45) if n else 1.0                                                # noqa: E731
    pic = next((c for c in CUES if c[0] <= t < c[1]), None)
    if row:
        names = row if isinstance(row, tuple) else (row,)
        size = P.get("size", 28)
        if how in ("parade", "swim"):
            step_, sp = 66, 26 if how == "parade" else 34
            for i in range(8):
                x = -95 + (step_ * i + (t - s) * sp) % (8 * step_)
                y = 119 + (3.5 * hop * ((i + k) % 2) if how == "parade" else 4 + 3.5 * math.sin(t * 1.6 + i * 1.3))
                cast(im, names[i % len(names)], x, y, size, t, i, 1.0)
        else:
            for i in range(6):
                y = 119 + (4.5 * hop if how == "hop" and (i + k) % 2 else 0)
                cast(im, names[i % len(names)], -6 + 64 * i + (3 * side * b if how == "sway" else 0), y, size, t + i * 0.37, i, grow(i))
    if pair and not pic:
        names = pair if isinstance(pair, tuple) else (pair,)
        for i, x in enumerate((31.5, 236.5)):
            y = 157 + (3.5 * hop if how in ("hop", "parade") else 1.5 + 1.5 * math.sin(t * 1.5 + i * 2))
            cast(im, names[i % len(names)], x, y, 44, t + i * 0.5, i, grow(i))
    if pic:
        d = t - pic[0]
        f = ease(d / 0.18) * (1.12 - 0.12 * ease((d - 0.18) / 0.2)) * (1 - ease((t - pic[1] + 0.15) / 0.15) * 0.9)
        for i, x in enumerate((31.5, 236.5)):
            cast(im, pic[2], x, 184 - 22 * f, 44, t, i, f)
    return im, e


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im, e = scene(t, n)
    if n and t - STARTS[n] < 0.5:                                    # a short cross fade from the scene before
        f = ease((t - STARTS[n]) / 0.5)
        im = scene(t, n - 1)[0] * (1 - f) + im * f
    for s, text, fill in P.get("title", []):                         # the song's own hook, big on the roof
        for w in [text.split("|")]:
            roof_line(im, t, [(v, s + 0.25 * i) for i, v in enumerate(w)], s + 2.6, (fill, (255, 255, 255)), (6, 6, 44))
    shutters(im, t, 0.75, COLS)
    end = P.get("end", D.SECS)
    return im * ease((t + 0.3) / 1.0) * (1 - ease((t - end + 2.2) / 2.0))


use(frame)
if __name__ == "__main__":
    cmd, rest = sys.argv[2], sys.argv[3:]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        mid = [(a + z) / 2 for a, z in zip(STARTS, STARTS[1:])]
        cue = {c[2]: c[0] + 0.6 for c in CUES}
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else sorted(mid + list(cue.values())))
    elif cmd == "video":
        D.video(rest[0])
    elif cmd == "make":
        D.video(str(FPP / (P["media"].rsplit(".", 1)[0] + ".mp4")))
