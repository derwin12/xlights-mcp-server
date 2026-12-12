"""Pitbull 'Fireball' - the 'Great Ball of Fire' shader burst at three big 'fireball' moments (--overlay, any model).

    python matrix_scenes.py stories/scenes/fireball_shader.py "F:/ShowFolderQA/Pitbull - Fireball (2026).xsq" \
        --model "Matrix - 2R" --size 48x32 --overlay --out ...

The user's own move from their 2025 'Fireball - Pitbull' sequence: a ~1 s Great Ball of Fire shader (size 400,
density 250, depth 10, rateX -660 / rateY 850 / rateZ 300, rotation 200) on the sung word 'fireball'. Used here
'strategically' (user), not on every 'fireball':
  1  the first 'I'm a fireball' (the first drop)          matrices, TV, whole house
  2  'fireball' after the second refrain (~2:33)          matrices, mega trees (zoom-in ramp, size 200)
  3  the last 'I'm a fireball' (~3:53)                    whole house, mega trees
Which moments a model gets comes from MOMENTS by its --model name.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_scenes import Fx, palette, snap  # noqa: E402
from fireball_common import GOLD, ORANGE, RED, times  # noqa: E402

PREFIX = "fb_shader"
FS = "F:/ShowFolderQA/Shaders/Great Ball of Fire.fs"
BASE = {"E_SLIDER_SHADERXYZZY_density": "250", "E_SLIDER_SHADERXYZZY_depth": "10",
        "E_SLIDER_SHADERXYZZY_offsetX": "0", "E_SLIDER_SHADERXYZZY_offsetY": "0",
        "E_SLIDER_SHADERXYZZY_rateX": "-660", "E_SLIDER_SHADERXYZZY_rateY": "850",
        "E_SLIDER_SHADERXYZZY_rateZ": "300", "E_SLIDER_SHADERXYZZY_rotation": "200",
        "E_SLIDER_SHADERXYZZY_size": "400", "E_SLIDER_Shader_Speed": "100", "E_TEXTCTRL_Shader_LeadIn": "0"}
TREE = {"E_SLIDER_SHADERXYZZY_size": "200", "E_TEXTCTRL_Shader_Offset_X": "0", "E_TEXTCTRL_Shader_Offset_Y": "0",
        "E_VALUECURVE_Shader_Zoom": "Active=TRUE|Id=ID_VALUECURVE_Shader_Zoom|Type=Ramp|Min=-100.00|Max=100.00|"
                                    "P1=-100.00|RV=TRUE|"}
MATRICES = ("Matrix Garage Left", "Matrix Garage Right", "Matrix - 2R", "Matrix - 1L", "TV-Right",
            "Matrix-mini-left", "Matrix-mini-right")
TREES = ("AAA Mega Super Tree", "AA Mega Tree")
HOUSE = ("99 Whole House w Matrix (last group)",)
MOMENTS = {**{m: (0, 1) for m in MATRICES}, **{m: (1, 2) for m in TREES}, **{m: (0, 2) for m in HOUSE}}


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1]


def build(s):
    model = model_arg()
    balls = times(s, "fireball")
    picks = [balls[0], next(t for t in balls if 150 < t < 160), balls[-1]]
    for k in MOMENTS.get(model, ()):
        t = picks[k]
        st = dict(BASE, E_0FILEPICKERCTRL_IFS=FS.replace("/", "\\"))
        if model in TREES:
            st.update(TREE)
        s.fx.append(Fx("Shader", snap(t), snap(t + 1.0), st, palette(RED, ORANGE, GOLD), 40, {}))
        print(f"  {model}: Great Ball of Fire {t:.2f}-{t + 1.0:.2f}")
    s.windows = [(0.0, 0.0)]
