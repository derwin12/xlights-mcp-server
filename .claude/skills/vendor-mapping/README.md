# Vendor mapping for xLights

Plans how a purchased xLights sequence should map onto **your** layout. It compares names, aliases, prop types,
sizes and submodels, then writes a report and an xLights `.xmap` file. It works with any layout.

## Install as a Claude Code skill

1. If you work inside a copy of this repository, the skill is already there. To use it everywhere, copy this folder to
   `~/.claude/skills/vendor-mapping` (Windows: `%USERPROFILE%\.claude\skills\vendor-mapping`).
2. Install Python 3.10 or newer, then `python -m pip install lxml`.
3. Start Claude Code and ask, for example: *"Map `D:\Downloads\Song.zip` onto my show folder `D:\MyShow`."*

## Or run it yourself

```
python -I scripts/map_vendor.py "Song.zip" "D:\MyShow" --out "mappings/Song"
python -I scripts/write_xmap.py xmap "mappings/Song/mapping.json" "D:\MyShow" "mappings/Song/Song.xmap"
```

Open `mappings/Song/mapping.html` to review the plan.

Using the `.xmap` in the xLights import window: the sequence you import into must already contain the props, or
xLights skips them without a message. Tick "Convert Render Style" there as well. `scripts/build_preview.py` takes care of that, imports, and renders a
preview video. It adds a sequence and the vendor's media to the show folder, so try it on a copy first.

## What it needs and what it will not do

- The package must hold the sequence (`.xsq`) and the vendor's `xlights_rgbeffects.xml`.
- Planning never changes your show folder, and nothing is sent anywhere by these scripts.
- Moving heads are not converted between different channel orders.
- Vendor props with nothing similar in your layout are listed, not forced onto something else.

Your own choices (leave a prop out, always use a certain match) go in a small JSON file; see `SKILL.md`.

## The app

[EasyMapper](https://github.com/derwin12/EasyMapper) runs this same engine (`backend/seqmapper/matcher.py`, an exact
copy of `scripts/map_vendor.py`) with a page to review and edit the mapping, render the `.fseq` and save an `.xmap`.
Change both copies together; `docs/DEVELOPING.md` there has the before/after check to run over many songs.
