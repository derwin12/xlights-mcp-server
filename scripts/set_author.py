"""Credit existing sequences to you: fills <author> and <author-website> from ~/.xlights-mcp/author.json
({"name": "...", "website": "..."}). New builds get the same credit from xsq_writer.

    python scripts/set_author.py SEQ.xsq [SEQ2.xsq ...]

Edits only the two <head> fields as text (the rest of the file is left byte for byte).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from xlights_mcp.config import AUTHOR_FILE, sequence_author  # noqa: E402

AUTHOR, AUTHOR_WEBSITE = sequence_author()


def stamp(p: Path):
    t = p.read_text(encoding="utf-8")
    head_end = t.index("</head>")
    h = t[:head_end]
    for tag, val in (("author", AUTHOR), ("author-website", AUTHOR_WEBSITE)):
        h, n = re.subn(rf"<{tag}>[^<]*</{tag}>|<{tag}\s*/>", f"<{tag}>{val}</{tag}>", h, count=1)
        if not n:
            h = h.replace("<head>", f"<head>\n    <{tag}>{val}</{tag}>", 1)
    p.write_text(h + t[head_end:], encoding="utf-8", newline="")
    print(f"{p.name}: author {AUTHOR}, website {AUTHOR_WEBSITE}")


if __name__ == "__main__":
    if not AUTHOR:
        sys.exit(f"No author set: create {AUTHOR_FILE} with name and website")
    for a in sys.argv[1:]:
        stamp(Path(a))
