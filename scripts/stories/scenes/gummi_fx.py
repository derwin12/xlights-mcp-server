"""Gummibar 'Ring The Bells' - native-effect prop moves written as PLANS (the run_plan idea of bieber_fx.py, on this song's
parts and drop-anchored bars).

The sway (user 2026-12-15: "lots of swaying movements", "a vertical line that moves across the prop"): SWING is a
Morph vertical line crossing the prop left -> right on one mark and right -> left on the next ({sx} / {ex} flip per
mark); on a group row it is Per Model Per Preview, so ONE line crosses the whole row of props. BOUNCE is the
SingleStrand version (Bounce from Left) for strand props.

A plan is {key: [move, ...]}; a part looks up its own name (ch3), then its kind (intro / verse / pre / build /
chorus / post / rap / outro). A move is a dict:
  fx  effect name;  st  settings (may use {k} {alt} {sx} {ex} {partn} {partalt})
  when  "span" / "bars" / "bars2" / "beats" / "beats2" / "drops" / a word prefix ("ding", "jump", ...) or "hooks" (ring / bells / ding)
  dur  seconds for word / drop / beat moves;  cols  "a" "b" "ab" "ba" "w" "aw" "bw" or a tuple of RGB
  z  layer (higher in front);  fade  (in, out);  only  [n, ...] = only the n-th part of that key
  ramp  for "span" in a build: the move speeds up - marks every 2 beats, then every beat, then every half beat
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
import gummi_common as FC  # noqa: E402
from gummi_common import WHITE, times  # noqa: E402
from bieber_fx import CURTAIN, FAN, GALAXY, ON, TWINKLE, WASH, f  # noqa: E402,F401

PM = "B_CHOICE_BufferStyle=Per Model Default"
PREVIEW = "B_CHOICE_BufferStyle=Per Model Per Preview"
SWING = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,"
         "E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel={acc},E_SLIDER_MorphDuration={dur},"
         "E_SLIDER_MorphEndLength={head},E_SLIDER_MorphStartLength={head},E_SLIDER_Morph_Repeat_Count=0,"
         "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,"
         "E_SLIDER_Morph_Start_X1={sx},E_SLIDER_Morph_Start_X2={sx},E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=100,"
         "E_SLIDER_Morph_End_X1={ex},E_SLIDER_Morph_End_X2={ex},E_SLIDER_Morph_End_Y1=0,E_SLIDER_Morph_End_Y2=100")
RISE = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,"
        "E_NOTEBOOK_Morph=Start,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration={dur},"
        "E_SLIDER_MorphEndLength={head},E_SLIDER_MorphStartLength={head},E_SLIDER_Morph_Repeat_Count=0,"
        "E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,"
        "E_SLIDER_Morph_Start_X1=0,E_SLIDER_Morph_Start_X2=100,E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=0,"
        "E_SLIDER_Morph_End_X1=0,E_SLIDER_Morph_End_X2=100,E_SLIDER_Morph_End_Y1=100,E_SLIDER_Morph_End_Y2=100")
BOUNCE = ("E_CHECKBOX_Chase_Group_All=1,E_CHOICE_Chase_Type1=Bounce from Left,E_CHOICE_Fade_Type=From Head,"
          "E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_SingleStrand_FX=Fireworks 1D,"
          "E_CHOICE_SingleStrand_FX_Palette=* Colors Only,E_CHOICE_Skips_Direction=Left,E_NOTEBOOK_SSEFFECT_TYPE=Chase,"
          "E_SLIDER_Color_Mix1={mix},E_SLIDER_FX_Intensity=128,E_SLIDER_FX_Speed=128,E_SLIDER_Number_Chases={n},"
          "E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,"
          "E_TEXTCTRL_Chase_Offset=0.0,E_TEXTCTRL_Chase_Rotations={rot}")
SHOCK = ("E_CHECKBOX_Shockwave_Blend_Edges=1,E_CHECKBOX_Shockwave_Scale=1,E_NOTEBOOK_Shockwave=Position,"
         "E_SLIDER_Shockwave_Accel=0,E_SLIDER_Shockwave_CenterX=50,E_SLIDER_Shockwave_CenterY=50,"
         "E_SLIDER_Shockwave_End_Radius={r},E_SLIDER_Shockwave_End_Width={w},E_SLIDER_Shockwave_Start_Radius=1,"
         "E_SLIDER_Shockwave_Start_Width={w}")


def swing(head=8, dur=60, acc=0):
    return SWING.format(head=head, dur=dur, acc=acc, sx="{sx}", ex="{ex}")


def _cols(part, spec):
    if isinstance(spec, tuple):
        return spec
    a, b = FC.COLS[part]
    return {"a": (a,), "b": (b,), "ab": (a, b), "ba": (b, a), "w": (WHITE,), "aw": (a, WHITE),
            "bw": (b, WHITE)}[spec]


def add(s, name, t0, t1, settings, colors, z, buf=PM, fade=(0, 0)):
    st = dict(p.split("=", 1) for p in ((buf + ",") if buf else "").__add__(settings).split(",") if "=" in p)
    if fade[0]:
        st["T_TEXTCTRL_Fadein"] = f"{fade[0]:.2f}"
    if fade[1]:
        st["T_TEXTCTRL_Fadeout"] = f"{fade[1]:.2f}"
    if snap(t1) > snap(t0):
        s.fx.append(Fx(name, snap(t0), snap(t1), st, palette(*colors), z, {}))


def ramp_marks(s, a, b):
    """A build speeding up: every 2 beats for the first half, every beat, then every half beat for the last quarter."""
    bts = s.cues.beats_in(a, b)
    out = []
    for i, t in enumerate(bts):
        k = (t - a) / max(0.1, b - a)
        nxt = bts[i + 1] if i + 1 < len(bts) else b
        if k < 0.5:
            if i % 2 == 0:
                out.append(t)
        elif k < 0.75:
            out.append(t)
        else:
            out += [t, (t + nxt) / 2]
    return out


def _turn(pattern, k, idx, n):
    """Props taking turns along a row (idx = this prop, 0..n-1 left to right; k = the mark number)."""
    if pattern == "wave":                                   # one prop per mark, left -> right
        return k % n == idx
    if pattern == "pingpong":                               # left -> right -> left (the sway across the row)
        seq = list(range(n)) + list(range(n - 2, 0, -1))
        return seq[k % len(seq)] == idx
    if pattern == "outin":                                  # the outside pair, then the next pair in, ...
        half = (n + 1) // 2
        return min(idx, n - 1 - idx) == k % half
    if pattern == "halves":                                 # left half and right half answer each other
        return (k % 2) == (1 if idx >= n / 2 else 0)
    if pattern == "odd":                                    # even / odd props alternate
        return (k + idx) % 2 == 0
    return True


def run_plan(s, plan, buf=PM, flip=False, idx=None, n=None):
    c = s.cues
    end = c.duration - 0.2
    seen = {}
    for part, (a, b) in FC.PARTS:
        key = part if part in plan else FC.KIND[part]
        moves = plan.get(key, [])
        seen[key] = seen.get(key, 0) + 1
        n = seen[key]
        b = min(b, end)
        if b - a < 0.2:
            continue
        if part == "intro":
            a = max(a, 0.3)
        for move in moves:
            if "only" in move and n not in move["only"]:
                continue
            when = move.get("when", "span")
            if when == "span":
                marks = [(a, b)]
            elif when == "ramp":
                pts = ramp_marks(s, a, b)
                marks = list(zip(pts, pts[1:] + [b]))
            elif when in ("bars", "bars2", "beats", "beats2"):
                pts = FC.bars(s, a, b) if when.startswith("bars") else c.beats_in(a, b)
                if when.endswith("2"):
                    pts = pts[::2]
                pts = ([a] if not pts or pts[0] > a + 0.15 else []) + pts
                marks = list(zip(pts, pts[1:] + [b]))
            elif when == "drops":
                marks = [(t, min(b, t + move.get("dur", 1.0))) for t in FC.DROPS if a - 0.05 <= t < b]
            elif when == "hooks":
                marks = [(t, min(b, t + move.get("dur", 1.0))) for t in FC.hooks(s, a, b)]
            else:
                marks = [(t, min(b, t + move.get("dur", 1.0))) for t in times(s, when, a, b)]
            for k, (p, q) in enumerate(marks):
                if "dur" in move and when not in ("span",):
                    q = min(q, p + move["dur"])
                if q - p < 0.08:
                    continue
                if "turn" in move and idx is not None and not _turn(move["turn"], k, idx, n):
                    continue
                alt = (k + int(flip)) % 2
                st = move["st"].format(k=k, alt=alt, partn=n, partalt=n % 2, sx=100 * alt, ex=100 * (1 - alt))
                cols = _cols(part, move.get("cols", "ab"))
                if move.get("cycle"):                       # one colour per mark, cycling the pair
                    cols = (cols[k % len(cols)],)
                add(s, move["fx"], p, q, st, cols, move.get("z", 0), move.get("buf", buf), move.get("fade", (0, 0)))
