"""Unquote one-word OS font names in Text effects: xLights' font picker (wxNativeFontInfo::FromUserString) only
understands quotes around a multi-word face ('segoe ui'); "bold 'arial' 23 windows-1252" makes it swallow the size and
encoding into the face name and show its default (Segoe UI, 9) - user 2026-12-03. Writes "bold arial 23 windows-1252",
the way xLights itself writes one-word faces. Backs each changed file up as .prefont.

    python scripts/fix_quoted_fonts.py SEQ.xsq [SEQ2.xsq ...]
"""
import re
import shutil
import sys

PAT = re.compile(r"(_Font=[a-z ]*?)'([A-Za-z0-9]+)'( )")

for p in sys.argv[1:]:
    with open(p, encoding="utf-8") as f:
        t = f.read()
    n2, n = PAT.subn(r"\1\2\3", t)
    if n:
        shutil.copy2(p, p + ".prefont")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(n2)
    print(f"{n:5d} fonts unquoted  {p}")
