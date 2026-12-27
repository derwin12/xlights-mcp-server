"""Bring finished production songs up to the current process, then make their story pictures fit any matrix size
(user 2026-12-02: "please fix these up ... perhaps the showstopper spinner and eflakes submodels").

    python scripts/refresh_story_songs.py [--only "Pitbull - Fireball (2026)" ...] [--skip-props] [--skip-fit]

Per song (production copies in E:/2023/ShowFolder3D, the table SONGS below):
  1. props (the file closed in xLights): add_spinner_submodels.py + add_flake_submodels.py (spinners / ornaments /
     ChromaFlakes / EFlake46 on submodels), add_nsr_trees.py (theme ornaments from the song's story.json, its hook
     word), add_pole_flakes.py (pattern variety), embed_faces.py (every drawn face the song's Faces effects use), then
     add_end_fade.py with the song's OWN end-fade length / fade-in / extra rows as found in the file (Hit The Road Jack
     keeps its 5.65 s fade). Chorus spans come from the song's Song Parts track.
  2. fit (user 2026-12-07, replaces the old story videos): fit_story_pictures.py - every story row's pictures become
     full-matrix transparent pictures with 'Scale To Fit' (motion drawn into embedded frame series), so the song plays
     on any matrix size with no .mov files; a row still on a story video is un-videoed first. Only needs xLights to
     close the file (port 49913).
Prints a line per step. Stops a song (not the run) if xLights refuses to close / open.
"""
import argparse
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from xlights_mcp.xlights.automation_client import call  # noqa: E402
import local_paths  # noqa: E402

PROD, AI = local_paths.SHOW, local_paths.AI
# production name -> (story.json stem in ShowFolderAI, hook word for the NSR star bursts)
SONGS = {
    "2WEI - Hit The Road Jack": ("2WEI-Hit-The-Road-Jack", "jack"),
    "Drayyix - You Spin Me Round x Big and Chunky": ("Drayyix-You-Spin-Me-Round-x-Big-and-Chunky", "spin"),
    "Alex Sampson - Pretty Baby": ("Alex-Sampson-Pretty-Baby", "pretty"),
    "Carly Rae Jepsen - Its Not Christmas Till Somebody Cries": (
        "Carly-Rae-Jepsen-Its-Not-Christmas-Till-Somebody-Cries", "cries"),
    "The Killers - Mr. Brightside": ("The-Killers-Mr-Brightside", "brightside"),
    "Luke Combs - Fast Car": ("Luke Combs - Fast Car", "car"),
    "Pitbull - Fireball (2026)": ("Pitbull-Fireball", "fireball"),
    "Beat Farmers - Happy Boy": ("Beat-Farmers-Happy-Boy", "happy"),
    "Jason Mraz - Snow in San Diego": ("Jason-Mraz-Snow-In-San-Diego", "diego"),
    "Teknova - Popcorn 2k18": ("Teknova-Popcorn-2k18", "pop"),
    "EON - Popcorn (Remix)": ("Popcorn-2012", "pop"),
    "Taylor Swift - Opalite (2026)": ("Taylor-Swift-Opalite", "opalite"),
    "Do You Wanna Build a Snowman - Kristen Bell (2026)": ("Frozen-Do-You-Want-To-Build-A-Snowman", "snowman"),
    "Bob Rivers - Decorations (2026)": ("Bob-Rivers-Decorations", "decorations"),
    "Taylor Swift - Patient Zero": ("Taylor-Swift-Patient-Zero", "zero"),
    "Mariah Carey - All I Want For Christmas Is You (2026)": ("Mariah-Carey-All-I-Want-For-Christmas-Is-You", "wish"),
    "Straight No Chaser - Text Me Merry Christmas (2026)": ("Straight-No-Chaser-Text-Me-Merry-Christmas", "merry"),
    "Garth Brooks - The Thunder Rolls": ("Garth-Brooks-The-Thunder-Rolls", "thunder"),
    "Garth Brooks - Friends In Low Places": ("Garth-Brooks-Friends-In-Low-Places", "low"),
}
# hand-picked ornament colours (the user approved these); other songs take theirs from the story.json
ORNAMENTS = {
    "The Killers - Mr. Brightside": "#FF1020,#FFC020,#40FFC0,#00E040,#FFC020,#FF1020,#FFFFFF,#40FFC0",
    "Carly Rae Jepsen - Its Not Christmas Till Somebody Cries": "#FF1020,#FF70B0,#80C8FF,#FFFFFF,#FF70B0,#FF1020,#80C8FF,#FFC040",
    "Straight No Chaser - Text Me Merry Christmas (2026)": "#FF1020,#FFC020,#20B0FF,#00E040,#FFFFFF,#FF1020",
    "Mariah Carey - All I Want For Christmas Is You (2026)": "#FF1020,#FFFFFF,#C0D0FF,#FFC040,#FF1020,#FFFFFF,#FFC040,#C0D0FF",
}
SINGERS = ["Bulb Red", "Bulb Green", "Bulb Blue", "Bulb Yellow", "Nellis Gnome", "Nelly Gnome"]


def py(*args):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, cwd=HERE)
    out = (r.stdout + r.stderr).strip().splitlines()
    if r.returncode:
        raise RuntimeError(f"{Path(args[0]).name}: " + " | ".join(out[-3:]))
    return out


def inspect(seq: Path):
    r = ET.parse(seq).getroot()
    db = [e.text or "" for e in r.find("EffectDB")]
    ee = r.find("ElementEffects")
    end = int(round(float(r.findtext("head/sequenceDuration")) * 1000))
    # chorus spans from Song Parts (merged when touching)
    spans = []
    sp = next((e for e in ee if e.get("type") == "timing" and e.get("name") == "Song Parts"), None)
    for e in (sp.iter("Effect") if sp is not None else []):
        if (e.get("label") or "").lower().startswith("chorus"):
            a, b = int(e.get("startTime")) / 1000, int(e.get("endTime")) / 1000
            if spans and a - spans[-1][1] < 0.5:
                spans[-1][1] = b
            else:
                spans.append([a, b])
    # end fade / fade-in / extra rows, as the file has them
    fade_secs, fade_in, also = 0.65, 0.0, []
    for el in ee:
        for e in el.iter("Effect"):
            s = db[int(e.get("ref"))] if e.get("ref") else ""
            if e.get("name") != "On" or "T_CHOICE_LayerMethod=Min" not in s:
                continue
            t0, t1 = int(e.get("startTime")), int(e.get("endTime"))
            if el.get("name", "").startswith("99 Whole House"):
                if t0 == 0 and "Eff_On_Start=0" in s:
                    fade_in = t1 / 1000
                elif t1 >= end - 50:
                    fade_secs = round((t1 - t0) / 1000, 3)
            elif t1 >= end - 50 and el.get("name") not in also:
                also.append(el.get("name"))
    # story models and the faces the song uses
    story, faces, singing = set(), set(), set()
    for el in ee:
        for e in el.iter("Effect"):
            s = db[int(e.get("ref"))] if e.get("ref") else ""
            if e.get("name") == "Pictures" and "MatrixScenes/" in s:
                story.add(el.get("name"))
            if e.get("name") == "Faces":
                singing.add(el.get("name"))
                for part in s.split(","):
                    if part.startswith("E_CHOICE_Faces_FaceDefinition="):
                        faces.add(part.split("=", 1)[1])
    # user 2026-12-04 (Frozen): the singing matrix (a Faces effect on the row, e.g. Matrix - 1L) stays live effects in
    # production as in QA - no video, so lyric retiming or a redrawn face never needs a re-export
    return spans, fade_secs, fade_in, also, sorted(story - singing), faces


def ornaments(stem):
    p = AI / f"{stem}.story.json"
    cols = []
    if p.exists():
        d = json.load(open(p, encoding="utf-8"))
        for sec in d.values():
            if isinstance(sec, dict):
                for role in ("megatree", "trees", "outline", "arches"):
                    for c in sec.get(role, []):
                        if c.upper() not in cols:
                            cols.append(c.upper())
    cols = cols[:8] or ["#FF1020", "#FFC040", "#FFFFFF", "#00C040"]
    while len(cols) < 8:
        cols += cols[:8 - len(cols)]
    return ",".join(cols)


def drawn_faces(names):
    lay = ET.parse(PROD / "xlights_rgbeffects.xml").getroot()
    out = []
    for m in lay.find("models"):
        for f in m.findall("faceInfo"):
            n = f.get("Name")
            if n in names and n not in out and f.get("Type", "Matrix") == "Matrix" and \
                    any(k.startswith("Mouth-") and v for k, v in f.attrib.items()):
                out.append(n)
    return out


def nsr(name, seq, stem, hook, ch):
    for line in py("add_nsr_trees.py", seq, "--chorus", ch, "--hook", hook,
                   "--ornaments", ORNAMENTS.get(name) or ornaments(stem), "--seed", stem)[-1:]:
        print("  " + line[:110])


def end_fade(seq, fade_secs, fade_in, also):
    fade = ["add_end_fade.py", seq, "--secs", fade_secs, "--also", *SINGERS, *[a for a in also if a not in SINGERS]]
    if fade_in:
        fade += ["--fade-in", fade_in]
    if fade_secs > 2:                    # a long fade with the music is a gradual ramp, not the black cut
        fade.append("--ramp")
    py(*fade)


def props(name, seq, stem, hook):
    spans, fade_secs, fade_in, also, story, faces = inspect(seq)
    ch = ";".join(f"{a:.1f}-{b:.1f}" for a, b in spans)
    if not ch:
        print(f"  no Chorus in Song Parts - prop passes skipped")
        return story
    print(f"  choruses {ch}; end fade {fade_secs} s, fade-in {fade_in} s, also {also}")
    for line in py("add_spinner_submodels.py", seq, "--chorus", ch, "--seed", stem)[:1]:
        print("  " + line[:110])
    for line in py("add_flake_submodels.py", seq, "--chorus", ch, "--seed", stem)[:1]:
        print("  " + line[:110])
    nsr(name, seq, stem, hook, ch)
    for line in py("add_pole_flakes.py", seq, "--chorus", ch, "--seed", stem)[-1:]:
        print("  " + line[:110])
    fs = drawn_faces(faces)
    if fs:
        args = ["embed_faces.py", seq]
        for f in fs:
            args += ["--face", f]
        for line in py(*args):
            print("  " + line[:110])
    end_fade(seq, fade_secs, fade_in, also)
    print("  " + py("check_xsq_refs.py", seq)[-1])
    return story


def fit(name, seq, story):
    """Story rows -> full-buffer Scale To Fit pictures (fit_story_pictures.py, user 2026-12-07); replaces the old
    .mov story videos (taken off first). Needs only the file closed in xLights."""
    try:
        call("closeSequence", force="false")
    except Exception as e:
        if "not open" not in str(e).lower():
            print(f"  xLights would not close the open sequence ({e}) - fit step skipped")
            return
    for line in py("fit_story_pictures.py", seq):
        if "re-enabled" not in line:
            print("  " + line[:120])
    print("  " + py("check_xsq_refs.py", seq)[-1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--skip-props", action="store_true")
    ap.add_argument("--skip-fit", "--skip-video", dest="skip_fit", action="store_true")
    ap.add_argument("--nsr-only", action="store_true", help="re-run only the NSR trees (+ the song's own end fade)")
    a = ap.parse_args()
    for name, (stem, hook) in SONGS.items():
        if a.only and name not in a.only:
            continue
        seq = PROD / f"{name}.xsq"
        print(f"== {name}", flush=True)
        if not seq.exists():
            print("  not found")
            continue
        try:
            if a.nsr_only:
                spans, fade_secs, fade_in, also, _, _ = inspect(seq)
                ch = ";".join(f"{p:.1f}-{q:.1f}" for p, q in spans)
                nsr(name, seq, stem, hook, ch)
                end_fade(seq, fade_secs, fade_in, also)
                print("  " + py("check_xsq_refs.py", seq)[-1])
                continue
            story = inspect(seq)[4]
            if not a.skip_props:
                story = props(name, seq, stem, hook)
            if not a.skip_fit:
                fit(name, seq, story)
        except Exception as e:
            print(f"  FAILED: {e}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
