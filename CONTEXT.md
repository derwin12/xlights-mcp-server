# Session Context

## Current Task
Justin Bieber "Megamix" built into production: `E:\2023\ShowFolder3D\Justin Bieber - Megamix (2026).xsq`, review render v8 (only render kept); rebuild with `F:\ShowFolderAI\SongWork\Justin-Bieber-Megamix\build_prod.sh`.

## Key Decisions
- A scene set per song of the megamix (bieber_*.py), no video - both garage doors carry a story; 2R is a DJ deck with song titles (hook = THAT / POWER).
- Nellis Gnome: user added hat / Hi Brim / Lo Brim submodels and the face def "Nellis Gnome w eye usage" (eyes Open, no eyes state); never edit shared face defs/states for one song. Gnome how-to now in the singing-gnomes skill.
- Missed sung words go in with add_lyric_phrase.py (timed off the vocal stem).

## Next Steps
- Optional: scan the whole song for sung stretches with no lyric marks; Nellis's pale gold body in What Do You Mean?
- Optional: add BieberDrawn face to the production layout (xLights closed); HD render + YouTube upload once approved.
- Earlier: 10 staged YouTube uploads (Studio, then `youtube_upload.py --fill`); remote_falcon/ stays uncommitted.
