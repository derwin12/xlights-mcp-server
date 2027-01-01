"""Glowing blue ghosts that sing a song: a silent 1920x1080 projector video from still pictures, with a real jaw-and-lip rig.

    python scripts/ghost_singers.py JOB.json grid NAME OUT.png        measure a new character (lip line, eyes, chin) on a grid
    python scripts/ghost_singers.py JOB.json poses OUT.png            every mouth shape of every singer, close up
    python scripts/ghost_singers.py JOB.json strip OUT.png [SEC ..]   eight frames in a row from each time: look at the in-betweens
    python scripts/ghost_singers.py JOB.json render OUT.mp4 [--workers 6]   OUT.mp4 (silent) and OUT_sound.mp4
    python scripts/ghost_singers.py JOB.json show NEWFOLDER OUT.mp4   small xLights show folder: one matrix, the video, a lyric track per singer

JOB.json (paths relative to it):
    {"song": "song.mp3", "vocals": "vocals16k.wav", "words": "fixed.json", "start": 29.5, "secs": 31.9, "offset": 0.0,
     "cast": ["bride", "groom"], "who": ["bride", "groom", "all", ...]}
words = phrases from transcribe_words.py / lyrics_align.py ([{start, end, text, words: [{w, s, e}]}], seconds of the whole song).
who = the singer(s) of each phrase inside start..start+secs ("bride+groom" or "all" for several); short lists repeat. vocals = the vocal stem,
same clock as the song; without it every syllable is equally loud. offset moves the mouths later (+) or earlier (-) in seconds.
Characters: scripts/assets/ghosts/NAME.png (768x1152, front view, mouth shut, pure black background) + measurements in ghosts.json.
"""
import json
import re
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path
from xml.sax.saxutils import quoteattr

import cv2
import numpy as np

W, H, FPS, Z = 1920, 1080, 30, 2
ASSETS = Path(__file__).with_name("assets") / "ghosts"
VOWELS = {"AI", "E", "O", "U", "AX"}
#        jaw  wide  round                     AX = the unstressed "uh" of the / a / jingle: hardly opens
POSE = {"AI": (.78, .05, 0), "E": (.40, .16, 0), "O": (.60, -.05, .24), "U": (.26, -.05, .42), "AX": (.28, .04, 0), "WQ": (.13, -.05, .44),
        "L": (.34, .04, 0), "etc": (.17, .05, 0), "FV": (.09, .06, 0), "MBP": (-.04, 0, .04)}


def ss(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def smooth(x, sec, fs):
    k = np.hanning(int(sec * fs) + 2)
    k /= k.sum()
    p = len(k)
    return np.convolve(np.pad(x, p, "edge"), k, "same")[p:-p]


def noise(w, h, cell, seed, octaves):
    r, o, k = np.random.default_rng(seed), np.zeros((h, w), np.float32), 1.
    for _ in range(octaves):
        g = np.pad(r.random((max(2, h // cell), max(2, w // cell)), np.float32), ((0, 1), (0, 1)), "wrap")
        o += k * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        k, cell = k / 2, max(2, cell // 2)
    o -= o.min()
    return o / o.max()


_v = np.linspace(0, 1.6, 4096)
TAB = (np.clip(np.stack([1.25 * _v**.85, .62 * _v**1.25, .34 * _v**1.6], 1) + np.clip(_v - .75, 0, 1)[:, None] * [.3, .75, .9], 0, 1) * 255).astype(np.uint8)


# ---------- the song: who sings what, when ----------
def phonemes(word):
    """[(xLights code, or AX)] from CMUdict. A word it does not know is read by its vowels."""
    import cmudict
    global _CMU
    try:
        _CMU
    except NameError:
        _CMU = cmudict.dict()
    base = {"AA": "AI", "AE": "AI", "AH": "AI", "AY": "AI", "EH": "E", "ER": "E", "IH": "E", "IY": "E", "EY": "E", "AO": "O", "OW": "O", "OY": "O", "AW": "O",
            "UH": "U", "UW": "U", "W": "WQ", "M": "MBP", "B": "MBP", "P": "MBP", "F": "FV", "V": "FV", "L": "L", "TH": "L", "DH": "L"}
    w = re.sub(r"[^a-z']", "", word.lower())
    pron = _CMU.get(w) or (_CMU.get(w.rstrip("'") + "g") if w.rstrip("'").endswith("in") else None)
    if pron:
        codes = ["AX" if p == "AH0" else base.get(p.rstrip("012"), "etc") for p in pron[0]]
    else:
        codes = [{"a": "AI", "e": "E", "i": "E", "o": "O", "u": "U", "w": "WQ", "m": "MBP", "b": "MBP", "p": "MBP", "f": "FV", "v": "FV", "l": "L"}.get(c, "etc") for c in w] or ["etc"]
    return [c for i, c in enumerate(codes) if i == 0 or c != codes[i - 1]]


def timing(job):
    """[(singers, [(word, start, end, [(code, start, end)])])] in clip time."""
    t0, secs, out = job["start"], job["secs"], []
    for p in json.loads(job["words"].read_text(encoding="utf-8")):
        ws = []
        for w in p["words"]:
            a, b = w["s"] - t0, w["e"] - t0
            if a < 0 or b > secs + .3 or b - a < .02:
                continue
            ph = phonemes(w["w"])
            vow = [c in VOWELS for c in ph]
            cons = min(.075, .45 * (b - a) / max(1, len(ph) - sum(vow))) if any(vow) else (b - a) / len(ph)
            v, x, ps = (b - a - cons * (len(ph) - sum(vow))) / max(1, sum(vow)), a, []
            for c, k in zip(ph, vow):
                ps.append((c, x, x + (v if k else cons)))
                x = ps[-1][2]
            ws.append((re.sub(r"^[^\w']+|[^\w']+$", "", w["w"]), a, b, ps))
        if ws:
            who = job["who"][len(out) % len(job["who"])]
            who = job["cast"] if who == "all" else who.split("+")
            if set(who) - set(job["cast"]):
                sys.exit(f"{who} is not in the cast {job['cast']}")
            out.append((who, ws))
    if not out:
        sys.exit("no words inside the clip: check start and secs")
    return out


def curves(job, tim):
    """Per frame and singer: jaw, wide, round, singing."""
    fs, secs = 240, job["secs"]
    n = int(secs * fs)
    loud = np.full(n, .9)
    if job.get("vocals"):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(job["start"]), "-t", str(secs), "-i", str(job["vocals"]), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.int16).astype(np.float32)
        e = np.array([np.sqrt((x[i:i + 320]**2).mean()) for i in range(0, len(x) - 320, 160)])
        loud = np.clip(smooth(np.interp(np.arange(n) / fs, np.arange(len(e)) / 100, e), .10, fs) / max(1, np.percentile(e, 88)), 0, 1.25)
    out, at = {}, lambda s: min(n, max(0, int((s + job.get("offset", 0)) * fs)))
    for g in job["cast"]:
        m, on = np.zeros((n, 3)), np.zeros(n)
        for who, ws in tim:
            if g not in who:
                continue
            a0 = ws[0][1]
            on[at(a0 - .35):at(ws[-1][2] + .25)] = 1
            m[at(a0 - .32):at(a0 - .08), 0] = .16                                   # a breath before the line
            for _, _, _, ps in ws:
                for c, a, b in ps:
                    i, j = at(a - .05), at(b - .05)                                 # the mouth leads the sound a little
                    o, wide, rnd = POSE[c]
                    if c in VOWELS:                                                 # short = small; held = opens, then eases closed
                        o = o * (.55 + .45 * min(1, (b - a) / .32)) * (1 - .28 * np.linspace(0, 1, max(0, j - i))**1.5) * (.62 + .45 * loud[i:j])
                    m[i:j, 0], m[i:j, 1], m[i:j, 2] = o, wide, rnd
        out[g] = np.stack([smooth(m[:, 0], .17, fs), smooth(m[:, 1], .20, fs), smooth(m[:, 2], .20, fs), smooth(on, .6, fs)], 1)[::fs // FPS].astype(np.float32)
    return out


# ---------- the picture ----------
def style(g, w):
    """Grey photo -> glow: dark inside, bright rim, brighter face."""
    m = (cv2.GaussianBlur(g, (0, 0), 4) > .07).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8))
    rim = np.exp(-cv2.distanceTransform(m, cv2.DIST_L2, 5) / 20) * m
    det = np.clip(g - cv2.GaussianBlur(g, (0, 0), 16), -.35, .35)
    face = 1 - ss(w["neck"] - 5, w["neck"] + 60, np.arange(g.shape[0], dtype=np.float32)[:, None] / Z)
    return np.clip(g * w["boost"] * (.30 + .36 * face) + 1.25 * det * m + rim * (.28 + .45 * g) + .25 * g * (1 - m), 0, 1.3).astype(np.float32)


def mouth(w, o, wide, rnd):
    """The face patch with the jaw open by o (0..1), corners out by wide, lips rounded by rnd. Upper and lower face are warped apart at the lip line."""
    u, v, a = w["u"], w["v"], w["half"]
    src, (ox, oy), jaw_px, k = w["F"][w["roi"]], w["o0"], max(-.6, o * w["open"]), wide - rnd

    def depth(x, y):
        return y - w["curve"] * np.clip((x / a)**2, 0, 1.6)

    def move(x, y, low):
        d = depth(x, y)
        dx = x * k * np.exp(-(x / (1.75 * a))**2 - (d / (1.25 * a))**2)
        lip = np.clip(1 - (x / a)**2, 0, 1)**.62
        if not low:
            return dx, -(.17 * jaw_px + 1.8 * max(0., wide)) * lip * np.exp(-np.clip(-d, 0, None) / (.55 * a))
        d = np.clip(d, 0, None)
        deep = ss(0, 1.1 * a, d)
        dy = jaw_px * (lip * (1 - deep) + .80 * np.exp(-np.abs(x / (2.5 * a))**3) * deep) * (1 - ss(w["chin"] - 2, w["chin"] + w["fall"], d))
        return dx, dy - .9 * rnd * np.exp(-(d / 5)**2) * lip

    half = []
    for low in (0, 1):
        x, y = u, v
        for _ in range(7):                                                          # where did this output pixel come from
            dx, dy = move(x, y, low)
            x, y = u - dx, v - dy
        half.append((x, depth(x, y), cv2.remap(src, ((x - ox) * Z).astype(np.float32), ((y - oy) * Z).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)))
    (xu, du, gu), (xl, dl, gl) = half
    au, al = 1 - ss(-.45, .45, du), ss(-.45, .45, dl)
    # behind the lips: dark throat, a tongue that rides the jaw, upper teeth fixed to the skull
    s = max(.35, 1 + k)
    q = np.clip(1 - (u / (a * s))**2, 0, 1)
    inside = .035 + .20 * min(1., max(0., jaw_px / 6)) * np.exp(-((u / (.62 * a * s))**2 + ((v - jaw_px - 1.2) / (.32 * max(jaw_px, 1) + 1.2))**2))
    teeth = ss(-.4, .5, 3.5 * q**.5 - .25 * np.abs(np.sin(np.pi * u / 4.1)) - v + .2) * q**.6
    gap = 1 - .28 * np.exp(-((np.mod(u + 2.05, 4.1) - 2.05) / .35)**2)
    inside = inside * (1 - teeth) + teeth * .50 * gap * (.55 + .45 * q) * (1 - .55 * min(1., rnd / .35))
    inside *= .45 + .55 * ss(-.5, 2.6, -dl) * ss(-.5, 1.6, du)
    hole = np.clip((1 - au) * (1 - al), 0, 1) * (1 - ss(.90, 1.02, np.abs((xu + xl) / 2 / a)))
    body = np.where(au + al < .05, np.where(np.abs(u) < a * 1.3, inside, gl), (gu * au + gl * al) / np.maximum(au + al, 1e-3))
    return body * (1 - hole) + inside * hole


def picture(name):
    im = cv2.imread(str(ASSETS / f"{name}.png"), 0)
    if im is None or im.shape != (1152, 768):
        sys.exit(f"{ASSETS / name}.png must exist and be 768x1152")
    return im


class Show:
    def __init__(self, job, song=True):
        self.job, self.cast = job, {}
        marks = json.loads((ASSETS / "ghosts.json").read_text(encoding="utf-8"))
        self.slot = W // len(job["cast"])
        for n, g in enumerate(job["cast"]):
            w = self.cast[g] = dict(marks[g])
            base = cv2.resize(picture(g), None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC)[:1440].astype(np.float32) / 255
            x0, y0 = int((w["lip"][0] - 62) * Z), int((w["lip"][1] - 40) * Z)
            yy, xx = np.mgrid[0:130 * Z, 0:124 * Z].astype(np.float32)
            w.update(F=style(base, w), x=n * self.slot, ph=2.6 * n, roi=(slice(y0, y0 + 130 * Z), slice(x0, x0 + 124 * Z)),
                     u=(xx + x0) / Z - w["lip"][0], v=(yy + y0) / Z - w["lip"][1], o0=(x0 / Z - w["lip"][0], y0 / Z - w["lip"][1]))
            e = np.zeros_like(base)
            for x, y in w["eyes"]:
                cv2.circle(e, (int(x * Z), int(y * Z)), 7, 1., -1)
            w["E"] = (cv2.GaussianBlur(e, (0, 0), 3) + 1.3 * cv2.GaussianBlur(e, (0, 0), 14)).astype(np.float32)
        self.gx, self.gy = (q.astype(np.float32) * 4 + 1.5 for q in np.meshgrid(np.arange(self.slot // 4), np.arange(H // 4)))
        self.n1, self.n2 = cv2.resize(noise(2048, 1080, 180, 1, 7), (1024, 540)), cv2.resize(noise(2048, 1080, 110, 2, 6), (1024, 540))
        self.frames = int(round(job["secs"] * FPS))
        r, knots = np.random.default_rng(5), np.arange(0, self.frames + 60, 26)
        self.drift = {g: [smooth(np.interp(np.arange(self.frames), knots, r.uniform(-1, 1, len(knots))), 1., FPS) for _ in range(3)] for g in job["cast"]}
        if song:
            self.tim = timing(job)
            self.cur = curves(job, self.tim)
            self.beats = np.array(beats(job))

    def frame(self, i):
        t, secs, f32 = i / FPS, self.job["secs"], np.float32
        out = np.zeros((H, W), f32)
        beat = float(np.interp(t, self.beats, np.arange(len(self.beats))))
        for g, w in self.cast.items():
            o, wide, rnd, on = (float(q) for q in self.cur[g][min(i, len(self.cur[g]) - 1)])
            d1, d2, d3 = (float(z[i]) for z in self.drift[g])
            f = w["F"].copy()
            if abs(o) + abs(wide) + rnd > .01:
                f[w["roi"]] = mouth(w, o, wide, rnd)
            f += w["E"] * f32(.20 + .55 * on + .10 * o)
            amp, sway, ph = .5 + .3 * on, float(np.sin(np.pi * beat / 2 + w["ph"])), w["ph"]
            rot, sc = float(np.radians(1.3 * sway * amp + .5 * d1)), w.get("scale", 1.85) * (1 + .02 * on)
            x, y = (self.gx - self.slot / 2) / sc, (self.gy - 1060 + (1 - float(np.cos(np.pi * beat))) * 2 * amp) / sc
            sx = 384 + float(np.cos(rot)) * x + float(np.sin(rot)) * y - 5 * sway * amp
            sy = 592 - float(np.sin(rot)) * x + float(np.cos(rot)) * y
            head = 1 - ss(w["neck"] - 10, w["neck"] + 75, sy)
            tilt = float(np.radians(2.0 * np.sin(np.pi * beat / 2 + ph - .6) * amp + 1.8 * d2))
            turn = (3.0 * d1 + 1.5 * sway * amp) * np.exp(-((sx - 384) / 45)**2)     # the middle of the face shifts more: reads as a turn
            sx, sy = sx + head * (tilt * (sy - w["neck"] - 40) + turn), sy - head * tilt * (sx - 384) + head * (2.2 * o + 1.6 * d3)
            sx = sx + ss(330, 700, sy) * 4 * np.sin(sy / 48 - f32(2.1 * t - ph))      # cloth
            mx, my = (cv2.resize((q * Z + .5).astype(f32), (self.slot, H)) for q in (sx, sy))
            out[:, w["x"]:w["x"] + self.slot] = cv2.remap(f, mx, my, cv2.INTER_LINEAR) * f32(.50 + .50 * on)
        yy = np.arange(0, H, 2, dtype=f32)[:, None]
        a, b = np.roll(self.n1, int(19 * t), 1)[:, :W // 2], np.roll(self.n2, -int(13.5 * t), 1)[:, :W // 2]
        mist = cv2.resize((np.clip(a * b * 2.6 - .3, 0, .9) * ss(740, 1060, yy)).astype(f32), (W, H))
        out *= (1 - .85 * ss(880, 1075, np.arange(H, dtype=f32)[:, None])).astype(f32)
        out = (out * (1 - .3 * mist) + .27 * mist) * f32(ss(0., .7, t) * (1 - ss(secs - .75, secs - .1, t)))
        sm = cv2.resize(out, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        v = out + f32(.25) * cv2.resize(cv2.GaussianBlur(sm, (0, 0), 4) + .5 * cv2.GaussianBlur(sm, (0, 0), 16), (W, H))
        return TAB[np.clip((v - .012) * (4095 / 1.6), 0, 4095).astype(np.uint16)]

    def face(self, i, g, size=400):
        """Close-up of one singer's mouth and eyes."""
        w, sc = self.cast[g], self.cast[g].get("scale", 1.85)
        x = int(w["x"] + self.slot / 2 + (w["lip"][0] - 384) * sc - size / 2)
        y = int(max(0, 1060 + (w["lip"][1] - 592) * sc - size * .6))
        return self.frame(i)[y:y + size, max(0, x):max(0, x) + size]


def beats(job):
    """Beat times of the clip, kept beside the job file."""
    f = job["file"].with_suffix(".beats.json")
    key = [str(job["song"]), job["start"], job["secs"]]
    if f.exists() and json.loads(f.read_text())["key"] == key:
        return json.loads(f.read_text())["beats"]
    import librosa
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(job["start"]), "-t", str(job["secs"]), "-i", str(job["song"]), "-f", "f32le", "-ac", "1", "-ar", "22050", "-"],
                         capture_output=True, check=True).stdout
    b = [float(x) for x in librosa.beat.beat_track(y=np.frombuffer(raw, np.float32), sr=22050, units="time")[1]]
    step = float(np.median(np.diff(b))) if len(b) > 2 else .6
    b = b or [0.]
    while b[-1] < job["secs"]:
        b.append(b[-1] + step)
    f.write_text(json.dumps({"key": key, "beats": b}))
    return b


# ---------- commands ----------
def grid(name, out):
    im = cv2.convertScaleAbs(picture(name), alpha=1.4)[60:320, 254:514]
    im = cv2.cvtColor(cv2.resize(im, None, fx=5, fy=5, interpolation=cv2.INTER_CUBIC), cv2.COLOR_GRAY2BGR)
    for k in range(0, 260, 10):
        c = (0, 220, 255) if k % 20 == 0 else (0, 110, 0)
        cv2.line(im, (k * 5, 0), (k * 5, 1300), c, 1)
        cv2.line(im, (0, k * 5), (1300, k * 5), c, 1)
        if k % 20 == 0:
            cv2.putText(im, str(254 + k), (k * 5 + 2, 12), 0, .42, (0, 255, 255), 1)
            cv2.putText(im, str(60 + k), (2, k * 5 + 13), 0, .42, (0, 255, 255), 1)
    cv2.imwrite(out, im)


def part(show, out, a, b):
    cv2.setNumThreads(1)
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17",
                           "-preset", "fast", "-threads", "2", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for i in range(a, b):
        ff.stdin.write(show.frame(i).tobytes())
    ff.stdin.close()
    sys.exit(ff.wait())


def render(job, out, workers):
    beats(job)                                                                      # once, before the workers need it
    n = int(round(job["secs"] * FPS))
    cuts = [round(k * n / workers) for k in range(workers + 1)]
    with tempfile.TemporaryDirectory() as td:
        runs = [subprocess.Popen([sys.executable, __file__, str(job["file"]), "part", f"{td}/{k}.mp4", str(cuts[k]), str(cuts[k + 1])]) for k in range(workers)]
        if any([r.wait() for r in runs]):
            sys.exit("a part failed")
        (Path(td) / "l.txt").write_text("".join(f"file '{k}.mp4'\n" for k in range(workers)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{td}/l.txt", "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    sound = out.with_name(out.stem + "_sound.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out), "-ss", str(job["start"]), "-t", str(job["secs"]), "-i", str(job["song"]), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"afade=t=in:d=0.15,afade=t=out:st={job['secs'] - .7}:d=0.7", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(sound)], check=True)
    print(out, sound, f"{n} frames")


def make_show(job, folder, video):
    """A new show folder (never an existing one): matrix, null controller, song clip, video and lyric tracks."""
    import shutil
    folder.mkdir(parents=True)
    shutil.copy(video, folder / "ghosts.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(job["start"]), "-t", str(job["secs"]), "-i", str(job["song"]), "-b:a", "192k", str(folder / "song.mp3")], check=True)
    root = folder.resolve().as_posix()
    (folder / "xlights_networks.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<Networks computer="" GlobalFPPProxy="" GlobalForceLocalIP="" AutoUpdateFromBase="0" BaseShowDir="">
	<Controller Id="1" xlId="{uuid.uuid4()}" Name="Demo (no output)" Description="" Type="Null" Vendor="" Model="" Variant="" ActiveState="Active" AutoLayout="0" AutoUpload="0" SuppressDuplicates="0" Monitor="1">
		<network Id="64001" NetworkType="NULL" MaxChannels="43200" Enabled="Yes" />
	</Controller>
</Networks>
''', encoding="utf-8")
    (folder / "xlights_rgbeffects.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<xrgb>
  <models type="rgb_effects">
    <model name="Ghost Screen" DisplayAs="Matrix" AlternateNodes="false" Antialias="1" Controller="Demo (no output)" Dir="L" LayoutGroup="Default" LowDefinition="100" NodesPerString="160" NoZig="false" NumStrings="90" PixelSize="4" RotateX="0.000000" RotateY="0.000000" RotateZ="0.000000" ScaleX="7.000000" ScaleY="7.000000" ScaleZ="1.000000" SourceVersion="2026.25" StartChannel="!Demo (no output):1" StartSide="T" StrandsPerString="1" StringType="RGB Nodes" Transparency="0" versionNumber="8" Vertical="false" WorldPosX="640.000000" WorldPosY="360.000000" WorldPosZ="0.000000" xlId="{uuid.uuid4()}">
    </model>
  </models>
  <modelGroups type="rgb_effects">
  </modelGroups>
  <view_objects>
  </view_objects>
  <layoutGroups>
  </layoutGroups>
</xrgb>
''', encoding="utf-8")

    def layer(rows):
        out, end = [], 0
        for label, a, b in rows:
            a, b = max(round(a * 40) * 25, end), round(b * 40) * 25
            if b > a:
                out.append(f'        <Effect label={quoteattr(label)} startTime="{a}" endTime="{b}" />')
                end = b
        return "      <EffectLayer>\n" + "\n".join(out) + "\n      </EffectLayer>\n"

    tim, names, tracks = timing(job), [], ""
    for g in job["cast"]:
        lines = [ws for who, ws in tim if g in who]
        names.append(f"Lyrics - {g.title()}")
        tracks += (f'    <Element type="timing" name="{names[-1]}">\n' + layer([(" ".join(w[0] for w in ws), ws[0][1], ws[-1][2]) for ws in lines])
                   + layer([(w[0].upper(), w[1], w[2]) for ws in lines for w in ws])
                   + layer([("AI" if p[0] == "AX" else p[0], p[1], p[2]) for ws in lines for w in ws for p in w[3]]) + "    </Element>\n")
    show = "".join(f'    <Element collapsed="false" type="timing" name="{n}" visible="true" views="Master View" active="{str(k == 0).lower()}" />\n' for k, n in enumerate(names))
    (folder / "ghosts.xsq").write_text(f'''<?xml version="1.0"?>
<xsequence BaseChannel="0" ChanCtrlBasic="0" ChanCtrlColor="0" FixedPointTiming="1" ModelBlending="true">
  <head>
    <version>2026.25</version>
    <sequenceTiming>25 ms</sequenceTiming>
    <sequenceType>Media</sequenceType>
    <mediaFile>{root}/song.mp3</mediaFile>
    <sequenceDuration>{job["secs"]:.3f}</sequenceDuration>
  </head>
  <ColorPalettes />
  <EffectDB>
    <Effect>E_FILEPICKERCTRL_Video_Filename={root}/ghosts.mp4</Effect>
  </EffectDB>
  <SequenceMedia>
    <Video path="{root}/ghosts.mp4" />
  </SequenceMedia>
  <DisplayElements>
{show}    <Element collapsed="false" type="model" name="Ghost Screen" visible="true" />
  </DisplayElements>
  <ElementEffects>
{tracks}    <Element type="model" name="Ghost Screen">
      <EffectLayer>
        <Effect ref="0" name="Video" startTime="0" endTime="{round(job["secs"] * 40) * 25}" />
      </EffectLayer>
    </Element>
  </ElementEffects>
</xsequence>
''', encoding="utf-8")
    print(folder / "ghosts.xsq")


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    file, what, args = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3:]
    if what == "grid":
        return grid(args[0], args[1])
    job = json.loads(file.read_text(encoding="utf-8"))
    job["file"] = file
    for k in ("song", "vocals", "words"):
        if job.get(k):
            job[k] = file.parent / job[k]
            if not job[k].exists():
                sys.exit(f"{k}: no file {job[k]}")
    if what == "part":
        part(Show(job), args[0], int(args[1]), int(args[2]))
    elif what == "render":
        render(job, Path(args[0]), int(args[args.index("--workers") + 1]) if "--workers" in args else 6)
    elif what == "show":
        make_show(job, Path(args[0]), args[1])
    elif what == "poses":
        show, rows, mid = Show(job), [], int(job["secs"] * FPS / 2)
        for g in job["cast"]:
            row = []
            for p in ((0, 0, 0), (.15, .05, 0), (.35, .14, 0), (.55, .04, 0), (.8, .05, 0), (.35, -.05, .24), (.6, -.05, .24), (.25, -.05, .42)):
                show.cur[g][mid] = (*p, 1)
                row.append(cv2.resize(show.face(mid, g, 300), (240, 240)))
            rows.append(np.hstack(row))
        cv2.imwrite(args[0], np.vstack(rows))
    elif what == "strip":
        show = Show(job)
        times = [float(t) for t in args[1:]] or [ws[len(ws) // 2][1] for _, ws in show.tim[:5]]
        rows = []
        for t in times:
            g = next((who[0] for who, ws in show.tim if ws[0][1] - .4 <= t <= ws[-1][2] + .2), job["cast"][0])
            rows.append(np.hstack([cv2.resize(show.face(min(show.frames - 1, int(t * FPS) + 2 * k), g), (240, 240)) for k in range(8)]))
        cv2.imwrite(args[0], np.vstack(rows))
        for g, c in show.cur.items():
            jaw = c[c[:, 3] > .8][:, 0]
            if len(jaw):
                print(f"{g}: jaw max {jaw.max():.2f}; closed {(jaw < .1).mean():.0%}, in between {((jaw >= .1) & (jaw < .45)).mean():.0%}, wide {(jaw >= .45).mean():.0%} of the singing")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
