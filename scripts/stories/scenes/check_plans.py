"""Every wall, roof and character a plan names must exist, scenes in order and inside the song."""
import re
from pathlib import Path

from projection_plans import SONGS
have = set(re.findall(r"^def (\w+)\(", "".join(Path(f"projection_cast{n}.py").read_text(encoding="utf-8") for n in ("", "2", "3")), re.M))
bad = 0
for k, p in SONGS.items():
    use = set(p.get("cues", {}).values())
    for a, b in zip(p["plan"], p["plan"][1:] + [(p["secs"],)]):
        use |= {"w_" + a[1], "r_" + a[2]} | {n for v in a[3:5] if v for n in ((v,) if isinstance(v, str) else v)}
        if not a[0] < b[0]:
            bad += 1
            print(k, "scene order", a[0], b[0])
        if a[5] not in ("hop", "parade", "swim", "sway"):
            print(k, "move", a[5])
    if use - have:
        bad += 1
        print(k, "missing", sorted(use - have))
print(len(SONGS), "songs,", bad, "problems")
