"""Put a short blank between repeated sung words on a lyric text matrix (user, Happy Boy: 'hubba hubba hubba' read as
one held word because each word's Text effect ended exactly where the next began).

    python scripts/blank_repeated_words.py SEQ.xsq [--model TV-Right] [--gap 80] [--all]

For every Text effect on the model whose next Text effect (same layer) shows the SAME word and starts within 40 ms of
its end, the effect's end moves to next_start - gap ms (never shorter than 100 ms). --all blanks between every pair of
touching words, not only repeats. Backs the sequence up to SEQ.xsq.preblank once.
"""

import argparse
import re
import shutil
from pathlib import Path

# any attribute order (map_sequence writes name/start/end/ref, retext_lyrics writes ref/name/start/end)
EFFECT = re.compile(r'<Effect (?=[^>]*\bname="Text")(?=[^>]*\bstartTime="(\d+)")(?=[^>]*\bendTime="(\d+)")'
                    r'(?=[^>]*\bref="(\d+)")[^>]*/>')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", default="TV-Right")
    ap.add_argument("--gap", type=int, default=80, help="blank before the next word, ms")
    ap.add_argument("--all", action="store_true", help="blank between all touching words, not only repeats")
    a = ap.parse_args()

    x = a.xsq.read_text(encoding="utf-8")
    db = re.search(r"<EffectDB>(.*?)</EffectDB>", x, re.S).group(1)
    settings = re.findall(r"<Effect>(.*?)</Effect>", db, re.S)

    def text_of(ref):
        m = re.search(r"E_TEXTCTRL_Text=([^,]*)", settings[int(ref)])
        return (m.group(1) if m else "").strip().lower()

    i = x.find(f'<Element type="model" name="{a.model}"', x.find("<ElementEffects"))
    if i < 0:
        raise SystemExit(f"no row {a.model}")
    j = x.find("</Element>", i)
    blk = x[i:j]
    changed = 0
    out = []
    for layer in re.split(r"(</EffectLayer>)", blk):
        effs = list(EFFECT.finditer(layer))
        repl = {}
        for e, n in zip(effs, effs[1:]):
            s0, e0, ref = int(e.group(1)), int(e.group(2)), e.group(3)
            s1 = int(n.group(1))
            if s1 - e0 > 40 or (not a.all and text_of(ref) != text_of(n.group(3))):
                continue
            new_end = max(s0 + 100, s1 - a.gap)
            if new_end < e0:
                repl[e.start()] = (e.group(0), e.group(0).replace(f'endTime="{e0}"', f'endTime="{new_end}"'))
        for pos in sorted(repl, reverse=True):
            old, new = repl[pos]
            layer = layer[:pos] + new + layer[pos + len(old):]
            changed += 1
        out.append(layer)
    bak = a.xsq.with_suffix(a.xsq.suffix + ".preblank")
    if not bak.exists():
        shutil.copy2(a.xsq, bak)
    a.xsq.write_text(x[:i] + "".join(out) + x[j:], encoding="utf-8")
    print(f"{a.model}: {changed} words end {a.gap} ms early ({'all touching' if a.all else 'repeats'})")


if __name__ == "__main__":
    main()
