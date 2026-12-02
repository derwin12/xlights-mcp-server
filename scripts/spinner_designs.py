"""Moves designed from the SS Spinner / Ornament submodel GEOMETRY (user 2026-12-02: "can you see the submodels and
layout to come up with other good effects?" - "I like them all ... go ahead, i like the variety").

Draw the parts with scripts/draw_submodels.py. Buffer facts the moves rely on (xLights: a 'horizontal' submodel has one
ROW per line, a 'vertical' one has one COLUMN per line; Morph/SingleStrand travel along x / y of that buffer):
  Ornament  Rings [8v]          columns = concentric rings, rim (x=0) -> centre
            Arms [6h]           rows = spokes, x runs rim -> centre along every spoke at once
            Spinner [6v]        columns = the same 6 spokes -> a chase across x steps spoke to spoke (clock hand)
            OuterDiamonds/Small Circles [6h]  rows = the 6 diamonds / 6 circles, the circles sit between the diamonds
            SpiralsCW/CCW [6v]  columns = spiral arms, y runs along each arm
            Petals [6h]         rows = the 6 scallops;  Outer Band [12v] columns = 12 rim segments
            Fireworks [6h] centre curls, Large Fireworks [6h] spokes with curled branches (x rim -> centre)
  SS        13 All Rings [17v]  columns = 17 rings;  Outer Band / Mid Band / Inner Bands = rim / middle / centre
            18/19 Swirl Right/Left [12v], 15 Spinners - All [24v] (spokes as columns), 47 Diamonds [12h] (12 rows)
            30 Geometric Explosion [12h], 23 Fireworks [12v], 65 Outer Balls [12h], 66 Stars / 67 More Stars (rim)
Small centre parts never play alone (user): they share the move with an outer part (Outer Ring / Petals / Outline ...).

A move is a list of Fx(sub, effect, b0, b1, settings, kind) in beats from the move start; MOVES[fam][name] =
(beats, [Fx...]). On the right-hand props submodels mirror and chases run the other way (mirror_settings).
"""
from collections import namedtuple

Fx = namedtuple("Fx", "sub eff b0 b1 settings kind")


def morph(x0, x1, y0, y1, ex0, ex1, ey0, ey1, start_len=20, end_len=20, style="Default"):
    """Morph: the head line goes from (x0,y0)-(x1,y1) to (ex0,ey0)-(ex1,ey1) over the effect (percent of the buffer)."""
    return (f"B_CHOICE_BufferStyle={style},E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,"
            f"E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Options,E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=0,"
            f"E_SLIDER_MorphEndLength={end_len},E_SLIDER_MorphStartLength={start_len},"
            f"E_SLIDER_Morph_End_X1={ex0},E_SLIDER_Morph_End_X2={ex1},E_SLIDER_Morph_End_Y1={ey0},"
            f"E_SLIDER_Morph_End_Y2={ey1},E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,"
            f"E_SLIDER_Morph_Stagger=0,E_SLIDER_Morph_Start_X1={x0},E_SLIDER_Morph_Start_X2={x1},"
            f"E_SLIDER_Morph_Start_Y1={y0},E_SLIDER_Morph_Start_Y2={y1}")


def sweep_x(frm, to, length=20):
    """A vertical bar travelling across the columns (x frm -> to)."""
    return morph(frm, frm, 0, 100, to, to, 0, 100, length, length)


def sweep_y(frm, to, length=20):
    """A horizontal bar travelling across the rows (y frm -> to)."""
    return morph(0, 100, frm, frm, 0, 100, to, to, length, length)


def grow_x(frm, to):
    """Draw along x and leave it lit (tail grows to the whole width)."""
    return morph(frm, frm, 0, 100, to, to, 0, 100, 1, 100)


def chase(direction="Left-Right", mix=17, rotations=1.0, chases=1, fade="From Head"):
    """SingleStrand chase across x (on a vertical submodel: from line to line)."""
    return (f"B_CHOICE_BufferStyle=Default,E_CHECKBOX_Chase_Group_All=0,E_CHOICE_Chase_Type1={direction},"
            f"E_CHOICE_Fade_Type={fade},E_CHOICE_SingleStrand_Colors=Palette,E_CHOICE_Skips_Direction=Left,"
            f"E_NOTEBOOK_SSEFFECT_TYPE=Chase,E_SLIDER_Color_Mix1={mix},E_SLIDER_Number_Chases={chases},"
            f"E_SLIDER_Skips_Advance=0,E_SLIDER_Skips_BandSize=1,E_SLIDER_Skips_SkipSize=1,E_SLIDER_Skips_StartPos=1,"
            f"E_TEXTCTRL_Chase_Rotations={rotations}")


ON = "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100"
ON_DECAY = "E_TEXTCTRL_Eff_On_End=0,E_TEXTCTRL_Eff_On_Start=100"
TWINKLE = ("E_CHECKBOX_Twinkle_ReRandom=0,E_CHECKBOX_Twinkle_Strobe=0,E_CHOICE_Twinkle_Style=New Render Method,"
           "E_SLIDER_Twinkle_Count=40,E_SLIDER_Twinkle_Steps=30")


def mirror_settings(s):
    """Right-hand prop: chases run the other way, x sweeps flip."""
    swap = {"Left-Right": "Right-Left", "Right-Left": "Left-Right"}
    out = []
    for part in s.split(","):
        k, _, v = part.partition("=")
        if k == "E_CHOICE_Chase_Type1" and v in swap:
            v = swap[v]
        out.append(f"{k}={v}" if _ else part)
    return ",".join(out)


ORN = {
    # rings light one after another, rim -> centre -> rim: one breath per bar
    "breathing_rings": (4, [Fx("Rings", "Morph", 0, 2, sweep_x(0, 100, 25), "chase"),
                            Fx("Rings", "Morph", 2, 4, sweep_x(100, 0, 25), "chase")]),
    # all 6 spokes shoot out from the centre on 1 and 3, the rim answers
    "centre_burst": (4, [Fx("Arms", "Morph", 0, 1, sweep_x(100, 0, 30), "chase"),
                         Fx("Outer Ring", "On", 0.75, 1.5, ON_DECAY, "hit"),
                         Fx("Arms", "Morph", 2, 3, sweep_x(100, 0, 30), "chase"),
                         Fx("Outer Ring", "On", 2.75, 3.5, ON_DECAY, "hit")]),
    # one spoke at a time, once round per bar (the other way on the right ornament)
    "clock_hand": (4, [Fx("Spinner", "SingleStrand", 0, 4, chase("Left-Right", 17, 1.0, 1, "From Head"), "chase"),
                       Fx("Outer Band", "Twinkle", 0, 4, TWINKLE, "bed")]),
    # centre flash with the rim segments, curls open, branches burst out, rim glows
    "firework": (4, [Fx("Center Flake", "On", 0, 0.5, ON_DECAY, "hit"),
                     Fx("Outer Band", "On", 0, 0.5, ON_DECAY, "hit"),
                     Fx("Fireworks", "Morph", 0.25, 1.25, sweep_x(100, 0, 40), "chase"),
                     Fx("Large Fireworks", "Morph", 1, 2.25, sweep_x(100, 0, 35), "chase"),
                     Fx("Outer Ring", "On", 2, 3.5, ON_DECAY, "bed")]),
    # 12 steps round the face: diamond, circle, diamond ... (circles half a step behind)
    "ring_walk": (4, [Fx("OuterDiamonds", "Morph", 0, 4, sweep_y(0, 100, 10), "chase"),
                      Fx("Small Circles", "Morph", 0.33, 4, sweep_y(0, 100, 10), "chase")]),
    # six little wheels turning (a dot running round each small circle) round a breathing centre star + petals
    "little_wheels": (4, [Fx("Small Circles", "SingleStrand", 0, 4, chase("Left-Right", 30, 2.0, 1), "bed"),
                          Fx("Center Star", "On", 0, 2, ON_DECAY, "hit"),
                          Fx("Petals", "On", 0, 2, ON_DECAY, "hit")]),
    # clockwise arms run out, anticlockwise arms run in half a beat later - a woven lattice
    "weave": (4, [Fx("SpiralsCW", "Morph", 0, 2, sweep_y(0, 100, 30), "chase"),
                  Fx("SpiralsCCW", "Morph", 0.5, 2.5, sweep_y(100, 0, 30), "chase"),
                  Fx("SpiralsCW", "Morph", 2, 4, sweep_y(0, 100, 30), "chase"),
                  Fx("SpiralsCCW", "Morph", 2.5, 4, sweep_y(100, 0, 30), "chase")]),
    # the petals draw themselves, then the diamonds fill
    "flower_open": (4, [Fx("Petals", "Morph", 0, 2, grow_x(0, 100), "bed"),
                        Fx("OuterDiamonds", "On", 2, 4, ON_DECAY, "bed")]),
    # 12 rim segments tick round twice a bar, a soft wash of the petals inside
    "ticking_rim": (4, [Fx("Outer Band", "SingleStrand", 0, 4, chase("Left-Right", 9, 2.0, 1, "None"), "chase"),
                        Fx("Petals", "Color Wash", 0, 4, "", "bed")]),
    # lub-dub: flake + outer ring, then star + petals - twice a bar
    "heartbeat": (4, [Fx("Center Flake", "On", 0, 0.45, ON_DECAY, "hit"), Fx("Outer Ring", "On", 0, 0.45, ON_DECAY, "hit"),
                      Fx("Center Star", "On", 0.5, 1.2, ON_DECAY, "hit"), Fx("Petals", "On", 0.5, 1.2, ON_DECAY, "hit"),
                      Fx("Center Flake", "On", 2, 2.45, ON_DECAY, "hit"), Fx("Outer Ring", "On", 2, 2.45, ON_DECAY, "hit"),
                      Fx("Center Star", "On", 2.5, 3.2, ON_DECAY, "hit"), Fx("Petals", "On", 2.5, 3.2, ON_DECAY, "hit")]),
}

SS = {
    # 17 rings stepped one way then back
    "rings_step": (4, [Fx("13 All Rings", "Morph", 0, 2, sweep_x(0, 100, 15), "chase"),
                       Fx("13 All Rings", "Morph", 2, 4, sweep_x(100, 0, 15), "chase")]),
    # rim -> middle -> centre (+ the outline with it), one band per beat
    "bands_close": (4, [Fx("Outer Band", "On", 0, 0.9, ON_DECAY, "hit"),
                        Fx("Mid Band", "On", 1, 1.9, ON_DECAY, "hit"),
                        Fx("Inner Bands", "On", 2, 3.5, ON_DECAY, "hit"),
                        Fx("70 Outline", "On", 2, 3.5, ON_DECAY, "hit")]),
    # centre -> middle -> rim
    "bands_open": (4, [Fx("Inner Bands", "On", 0, 0.9, ON_DECAY, "hit"),
                       Fx("70 Outline", "On", 0, 0.9, ON_DECAY, "hit"),
                       Fx("Mid Band", "On", 1, 1.9, ON_DECAY, "hit"),
                       Fx("Outer Band", "On", 2, 3.5, ON_DECAY, "hit")]),
    # swirl arms turning (Swirl Right on the left spinner, Swirl Left on the right one - mirrored)
    "swirl_turn": (4, [Fx("18 Swirl Right", "SingleStrand", 0, 4, chase("Left-Right", 25, 2.0, 1), "chase")]),
    # scattered stars twinkling round the rim with the outer balls breathing
    "star_sparkle": (4, [Fx("66 Stars", "Twinkle", 0, 4, TWINKLE, "bed"),
                         Fx("67 More Stars", "Twinkle", 0, 4, TWINKLE, "bed"),
                         Fx("65 Outer Balls", "On", 0, 2, ON_DECAY, "hit")]),
    # geometric explosion, fireworks run out along their arms, the outer balls catch it
    "explosion": (4, [Fx("30 Geometric Explosion", "On", 0, 0.6, ON_DECAY, "hit"),
                      Fx("23 Fireworks", "Morph", 0.4, 1.6, sweep_y(0, 100, 35), "chase"),
                      Fx("65 Outer Balls", "On", 1.4, 2.6, ON_DECAY, "hit")]),
    # the 12 diamonds lit one after another round the face
    "diamond_walk": (4, [Fx("47 Diamonds", "Morph", 0, 4, sweep_y(0, 100, 8), "chase")]),
    # all 24 spokes burst out from the centre twice a bar
    "spoke_burst": (4, [Fx("15 Spinners - All", "Morph", 0, 1.5, sweep_y(0, 100, 30), "chase"),
                        Fx("65 Outer Balls", "On", 1.2, 2, ON_DECAY, "hit"),
                        Fx("15 Spinners - All", "Morph", 2, 3.5, sweep_y(0, 100, 30), "chase"),
                        Fx("65 Outer Balls", "On", 3.2, 4, ON_DECAY, "hit")]),
}

# ChromaFlake 36 3 Prong (96 px): Arm1..Arm6 run clockwise from the left arm; SnowBurst [9h] rows = layers centre
# (row 0) -> V tips; Tips [6h] the 6 V ends; Spokes A/B every other arm; Outer Ring 18 rim points; Inner Star a small
# centre hexagon (centre part -> always with Tips / Outer Ring)
CF = {
    # one arm at a time, round once per bar (anticlockwise on the right flake: Arm k <-> Arm 7-k)
    "arm_clock": (4, [Fx(f"Arm{k + 1}", "On", k * 4 / 6, k * 4 / 6 + 0.7, ON_DECAY, "hit") for k in range(6)]),
    # the flake bursts out from the centre hexagon to the V tips, the tips catch it
    "snowburst": (4, [Fx("SnowBurst", "Morph", 0, 1.2, sweep_y(0, 100, 30), "chase"),
                      Fx("Tips", "On", 1, 1.8, ON_DECAY, "hit"),
                      Fx("SnowBurst", "Morph", 2, 3.2, sweep_y(0, 100, 30), "chase"),
                      Fx("Tips", "On", 3, 3.8, ON_DECAY, "hit")]),
    # every other arm, swapping each beat
    "spoke_swap": (4, [Fx("Spokes A", "On", 0, 0.9, ON_DECAY, "hit"), Fx("Spokes B", "On", 1, 1.9, ON_DECAY, "hit"),
                       Fx("Spokes A", "On", 2, 2.9, ON_DECAY, "hit"), Fx("Spokes B", "On", 3, 3.9, ON_DECAY, "hit")]),
    # lub-dub: centre star + tips, then the rim points
    "heartbeat": (4, [Fx("Inner Star", "On", 0, 0.45, ON_DECAY, "hit"), Fx("Tips", "On", 0, 0.45, ON_DECAY, "hit"),
                      Fx("Outer Ring", "On", 0.5, 1.2, ON_DECAY, "hit"),
                      Fx("Inner Star", "On", 2, 2.45, ON_DECAY, "hit"), Fx("Tips", "On", 2, 2.45, ON_DECAY, "hit"),
                      Fx("Outer Ring", "On", 2.5, 3.2, ON_DECAY, "hit")]),
    # frost: the arms twinkle, the tips flash on 1 and 3
    "frost": (4, [Fx("Arms", "Twinkle", 0, 4, TWINKLE, "bed"),
                  Fx("Tips", "On", 0, 0.8, ON_DECAY, "hit"), Fx("Tips", "On", 2, 2.8, ON_DECAY, "hit")]),
}

# EFlake46 (450 px): every part has 6 rows = the 6 arms (Spinner long spokes, Spinner Short, Spokes, Arms, Tips,
# Spiral CW / CCW with x running out along each arm); Burst [8h] rows = layers centre (row 0) -> white tips;
# Petals a small centre flower (centre part -> always with Tips); Backlights 60 pixels scattered behind
EF = {
    # layer by layer from the centre to the tips, twice a bar
    "burst_out": (4, [Fx("Burst", "Morph", 0, 1.5, sweep_y(0, 100, 25), "chase"),
                      Fx("Tips", "On", 1.2, 2, ON_DECAY, "hit"),
                      Fx("Burst", "Morph", 2, 3.5, sweep_y(0, 100, 25), "chase"),
                      Fx("Tips", "On", 3.2, 4, ON_DECAY, "hit")]),
    # the star changes size: long spokes, short spokes, long, short
    "star_size": (4, [Fx("Spinner", "On", 0, 0.9, ON_DECAY, "hit"), Fx("Spinner Short", "On", 1, 1.9, ON_DECAY, "hit"),
                      Fx("Spinner", "On", 2, 2.9, ON_DECAY, "hit"), Fx("Spinner Short", "On", 3, 3.9, ON_DECAY, "hit")]),
    # clockwise spirals run out, anticlockwise run in half a beat later
    "weave": (4, [Fx("Spiral CW", "Morph", 0, 2, sweep_x(0, 100, 30), "chase"),
                  Fx("Spiral CCW", "Morph", 0.5, 2.5, sweep_x(100, 0, 30), "chase"),
                  Fx("Spiral CW", "Morph", 2, 4, sweep_x(0, 100, 30), "chase"),
                  Fx("Spiral CCW", "Morph", 2.5, 4, sweep_x(100, 0, 30), "chase")]),
    # the centre flower opens with the tips, then the arms glow
    "bloom": (4, [Fx("Petals", "On", 0, 1.2, ON_DECAY, "hit"), Fx("Tips", "On", 0, 1.2, ON_DECAY, "hit"),
                  Fx("Spokes", "On", 1, 3, ON_DECAY, "bed")]),
    # one arm at a time round the flake over the bar, backlights twinkling behind
    "arm_clock": (4, [Fx("Spokes", "Morph", 0, 4, sweep_y(0, 100, 12), "chase"),
                      Fx("Backlights", "Twinkle", 0, 4, TWINKLE, "bed")]),
    # quiet: backlights twinkle, tips breathe on 1 and 3
    "backlight_glow": (4, [Fx("Backlights", "Twinkle", 0, 4, TWINKLE, "bed"),
                           Fx("Tips", "On", 0, 1.5, ON_DECAY, "hit"), Fx("Tips", "On", 2, 3.5, ON_DECAY, "hit")]),
}

# Spiral X NSR (Tree) 1 / 2 (84x200 custom): Spiral Big [1v] and Front Spiral [1v] run from the base (y=0) up to the
# star, so a y sweep 0 -> 100 climbs; Star [2h] outline + inner; Green Tree [1h] the cone; Outline the triangle's edge;
# Ball 1..12 in rows from the top: 1 / 2-3 / 4-6 / 7-9 / 10-12 (Balls [12h] all of them, one row each)
BALL_ROWS = [["Ball 1"], ["Ball 2", "Ball 3"], ["Ball 4", "Ball 5", "Ball 6"], ["Ball 7", "Ball 8", "Ball 9"],
             ["Ball 10", "Ball 11", "Ball 12"]]
NSR = {
    # light climbs the whole spiral to the top, the star bursts
    "climb": (4, [Fx("Spiral Big", "Morph", 0, 2.6, sweep_y(0, 100, 25), "chase"),
                  Fx("Star", "On", 2.4, 3.8, ON_DECAY, "hit")]),
    # two quick climbs a bar (choruses)
    "climb_fast": (4, [Fx("Spiral Big", "Morph", 0, 1.6, sweep_y(0, 100, 30), "chase"),
                       Fx("Star", "On", 1.5, 2.0, ON_DECAY, "hit"),
                       Fx("Spiral Big", "Morph", 2, 3.6, sweep_y(0, 100, 30), "chase"),
                       Fx("Star", "On", 3.5, 4.0, ON_DECAY, "hit")]),
    # the ornaments light row by row from the top down, the star last
    "ball_cascade": (4, [Fx(b, "On", r * 0.6, r * 0.6 + 1.2, ON_DECAY, "hit") for r, row in enumerate(BALL_ROWS)
                         for b in row] + [Fx("Star", "On", 3.0, 4.0, ON_DECAY, "hit")]),
    # a swoosh up the front of the spiral on 1 and 3
    "front_swoosh": (4, [Fx("Front Spiral", "Morph", 0, 0.8, sweep_y(0, 100, 45), "chase"),
                         Fx("Star", "On", 0.7, 1.2, ON_DECAY, "hit"),
                         Fx("Front Spiral", "Morph", 2, 2.8, sweep_y(0, 100, 45), "chase"),
                         Fx("Star", "On", 2.7, 3.2, ON_DECAY, "hit")]),
    # light runs down the outline from the star to the base, the balls glow under it
    "outline_fall": (4, [Fx("Star", "On", 0, 0.6, ON_DECAY, "hit"),
                         Fx("Outline", "Morph", 0.3, 2.3, sweep_y(100, 0, 25), "chase"),
                         Fx("Balls", "On", 2.0, 4.0, ON_DECAY, "bed")]),
    # quiet: the star and the ornaments twinkle
    "twinkle": (4, [Fx("Star", "Twinkle", 0, 4, TWINKLE, "bed"), Fx("Balls", "Twinkle", 0, 4, TWINKLE, "bed")]),
}

MOVES = {"ORN": ORN, "SS": SS, "CF": CF, "EF": EF, "NSR": NSR}
