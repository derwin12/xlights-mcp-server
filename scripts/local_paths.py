"""Where this computer keeps its show, so no script needs a drive letter in it.

    python scripts/local_paths.py                 show what is used, and where each setting came from

SHOW  the show folder (layout, sequences, Audio)      AI    scratch folder of the song pipeline (story.json, SongWork)
QA    test show folder                                WORK  working files of each song
FPP   finished projector videos

For each one the first of these that is set wins:
1. an environment variable: XLIGHTS_SHOW, XLIGHTS_AI, XLIGHTS_QA, XLIGHTS_WORK, XLIGHTS_FPP
2. scripts/local_paths.json (not in the repo): {"show": "D:/Lights/MyShow", "ai": "...", "qa": "...", "work": "...", "fpp": "..."}
3. the author's own folders, when they exist
4. the xlights MCP server's active show; the others then live inside the show folder
"""
import json
import os
from pathlib import Path

_FILE = Path(__file__).with_name("local_paths.json")
_SET = json.loads(_FILE.read_text(encoding="utf-8-sig")) if _FILE.exists() else {}
_OLD = {"show": "E:/2023/ShowFolder3D", "ai": "F:/ShowFolderAI", "qa": "F:/ShowFolderQA"}
SOURCE = {}


def _mcp_show():
    """The MCP server's active show, read straight from its file: the scripts also run without the package."""
    f = Path.home() / ".xlights-mcp/config.json"
    try:
        d = json.loads(f.read_text(encoding="utf-8-sig"))
        return d.get("show_folders", {}).get(d.get("active_show", ""))
    except (OSError, ValueError):
        return None


def _pick(key, fallback):
    env = os.environ.get("XLIGHTS_" + key.upper())
    for source, value in (("environment", env), ("local_paths.json", _SET.get(key))):
        if value:
            SOURCE[key] = source
            return Path(value).expanduser()
    old = Path(_OLD[key]) if key in _OLD else None
    if old and old.exists():
        SOURCE[key] = "author's folder"
        return old
    SOURCE[key] = "default"
    return Path(fallback) if fallback else old


SHOW = _pick("show", _mcp_show())
AI = _pick("ai", SHOW)
QA = _pick("qa", SHOW)
WORK = _pick("work", AI / "SongWork")
FPP = _pick("fpp", SHOW / "Projection/For FPP")


def local(path):
    """A path written with one of the author's folders, on this computer."""
    p = str(path).replace("\\", "/")
    for old, new in ((_OLD["ai"] + "/SongWork", WORK), (_OLD["show"], SHOW), (_OLD["ai"], AI), (_OLD["qa"], QA)):
        if p == old or p.startswith(old + "/"):
            return new / p[len(old) + 1:]
    return Path(path)


if __name__ == "__main__":
    for k, v in (("show", SHOW), ("ai", AI), ("qa", QA), ("work", WORK), ("fpp", FPP)):
        print(f"{k:5} {v}   ({SOURCE[k]}{'' if v.exists() else '; does not exist yet'})")
