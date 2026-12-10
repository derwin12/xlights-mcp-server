# Show folders: roles instead of hard-coded paths

The skills and the helper scripts never store machine paths. They ask for a **role** and
`scripts/show_folders.py` turns it into a path on the current machine. That way the same skill text works on the
PC where a show is built, on a laptop, and in CI.

| Role | Kind | What it is |
| --- | --- | --- |
| `ai` (alias `dev`) | show | AI/dev show folder: sequences are built here first |
| `qa` (aliases `test`) | show | QA/test layout the finished sequence is mapped onto |
| `prod` (aliases `production`, `3d`) | show | Production layout that drives the real show |
| `studio` (aliases `wiki-test`, `scratch`) | show | Throwaway show folder used for manual screenshots |
| `wiki` | path | Local clone of the xLights wiki repository |
| `manual` | path | Local clone of the xLights GitBook manual |
| `src` (aliases `xlights-src`, `source`) | path | Local clone of the xLights source tree |
| `wiki-images` | path | Wiki screenshots folder (usually `<wiki>/images`) |

Roles in `show` folders also have an **MCP show name** - the name used by `list_shows` / `switch_show` in the
xLights MCP server. That is not always the folder name (an MCP config may call the QA folder `main`), so resolve it
with `--name` instead of guessing.

## Quick start

Straight after the MCP server's first run it has only *detected* folders (it records them in `detected_folders`
and waits to be told). `--init` adopts a single detected folder for `ai`/`qa`/`prod`, so:

```bash
python scripts/show_folders.py --init     # writes ~/.xlights-mcp/roles.json
python scripts/show_folders.py --list     # what does this machine resolve?
```

`--ensure` does the same but only when the file is missing, so it is safe to call from a setup script or a skill.
`--init` fills in the `show` roles from the xLights MCP config (`~/.xlights-mcp/config.json`) where it can, and
leaves the rest empty for you to fill in:

```json
{
  "roles": {
    "ai":   { "kind": "show", "path": "F:/ShowFolderAI",   "show": "ShowFolderAI" },
    "qa":   { "kind": "show", "path": "F:/ShowFolderQA",   "show": "main" },
    "prod": { "kind": "show", "path": "E:/2023/ShowFolder3D", "show": "3D" },
    "wiki": { "kind": "path", "path": "H:/XlightsSourceDir/xLights.wiki" }
  }
}
```

`roles.example.json` is the same shape with empty paths, if you prefer to start from a copy.

A role entry may be shortened to just a path (`"ai": "F:/ShowFolderAI"`); then the MCP show name falls back to the
name configured in `~/.xlights-mcp/config.json`, then to the folder name.

## Environment variables

Every role can be overridden per shell, which is how skills export them:

```bash
export SHOW_AI="$(python scripts/show_folders.py ai)"          # path, forward slashes
export SHOW_AI_NAME="$(python scripts/show_folders.py ai --name)"  # MCP show name
```

The variables the resolver itself reads are:

| Kind | Variable | Example |
| --- | --- | --- |
| show | `XLIGHTS_SHOW_<ROLE>` | `XLIGHTS_SHOW_AI=F:/ShowFolderAI` |
| path | `XLIGHTS_PATH_<ROLE>` | `XLIGHTS_PATH_WIKI=~/xLights.wiki` |

Windows PowerShell: `$env:XLIGHTS_SHOW_AI = 'F:/ShowFolderAI'`. Use forward slashes (`F:/ShowFolderAI`) or
doubled backslashes in JSON; a single backslash is an escape character.

## Resolution order

1. `XLIGHTS_SHOW_<ROLE>` / `XLIGHTS_PATH_<ROLE>` environment variable.
2. `~/.xlights-mcp/roles.json`.
3. For show roles only: `~/.xlights-mcp/config.json` `show_folders`, matched by MCP show name, then role name, then
   `active_show`, then the single configured show, then the single auto-detected folder (`detected_folders`). Two or
   more detected folders are never guessed - the error lists them and asks which one the role is.
4. Otherwise it fails with the exact environment variable and JSON snippet to add - it never guesses a path.

## From Python

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # the scripts/ dir
from show_folders import show_path, show_name

show_path("ai")      # 'F:/ShowFolderAI'
show_name("qa")      # 'main'
```

`show_path()` returns forward slashes (safe inside `.xsq` files and for the automation API). Add
`scripts/` to `sys.path` the way the other scripts do it, or just call the CLI.

## From the command line

```bash
python scripts/show_folders.py ai            # F:/ShowFolderAI
python scripts/show_folders.py qa --name     # main
python scripts/show_folders.py wiki          # H:/XlightsSourceDir/xLights.wiki
python scripts/show_folders.py --json        # every role, with description
```

## Relation to the MCP server config

`~/.xlights-mcp/config.json` is the xLights MCP server's own config (show folders, FPP host, audio cache). Roles are
a thin layer on top: `show_folders.py` reads it when `roles.json` has no path for a role, so a machine that only
configures the MCP server still works.
