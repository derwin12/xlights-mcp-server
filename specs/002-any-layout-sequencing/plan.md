# Any-layout song sequencing: plan

Status: decisions made 2026-12-19; phase 1 built, awaiting the author's review.

Phase 1 result (2026-12-19): `propose_layout_profile` tool, `scripts/layout_roles.py`, module
`xlights_mcp/xlights/layout_profile.py`. On ShowFolder3D it agrees with 11 of the 18 map entries, short of the 16
target. Every miss is listed by `--compare`: the four singer rows (the right four bulbs, but which one sings male /
female cannot be read from the layout), Arches and House Outline (the map adds Yard Boarders and Spiral Trees by
taste) and Stars (adds a stray 3D Star). All are one-time corrections in the saved profile. Sample, Basic and Test
layouts give sensible proposals with every gap reported.

## Goal

Someone clones this repo, points it at their own show folder, gives a song, and gets a full sequence on their props that
renders and is worth refining by hand. They never edit a script and do not need any of the author's show folders.

**Not a goal:** the same sequence the author's house gets. Song stories (drawn scenes, jokes, one-off props) are written
per song with the user. This plan makes the starting point and the tools portable, not the taste.

## What we have today

- A song is built on a small base layout (ShowFolderAI), then `map_sequence.py` copies it to the real house with
  `maps_ai_to_production.json`: **18 base names -> this house's names**. That map is most of what "another layout" needs.
- The base layout itself is not in the repo, and `song_to_package.py` defaults to its drive path.
- 30 shared scripts then dress the house. Most take the sequence as an argument; the ties are default prop names
  (gnomes, bulbs, MH-1..8, "99 Whole House w Matrix (last group)", spinner submodels). Few contain drive paths.
- About 300 of 809 tracked script files contain drive paths, mostly per-song files. Those stay as examples.
- `template_engine.map_roles()` already sorts a layout into rough roles (hero / pulse / chase) and finds a whole-house
  group. The remapper has a name/type matcher. Both are starting points, not enough on their own.

## Design

**1. Base layout in the repo.** A cut-down copy with only the props the base build uses: no controllers, addresses,
network data or purchased models. Everyone builds on it, then maps.

**2. `layout_profile.json`, one per show folder, saved beside the layout (never in the repo).** Proposed by the tool from
`xlights_rgbeffects.xml`, corrected once by the user, then reused for every song. Example:

    {
      "roles": {
        "mega_tree":      [{"name": "My Mega Tree", "grid": [16, 50]}],
        "matrix_story":   [{"name": "Garage Matrix", "grid": [64, 32]}],
        "matrix_lyrics":  [{"name": "P5 Sign", "grid": [128, 32]}],
        "outline":        ["GRP House Outline"],
        "arches":         ["GRP Arches"],
        "singers":        [{"name": "Bulb 1", "face": "Bulb Face", "voice": "lead"}],
        "moving_heads":   [],
        "whole_house":    "GRP Everything"
      },
      "skip": ["Porch Flood Spare"]
    }

Roles: mega_tree, topper, matrix_story, matrix_lyrics, matrix_video, singers, outline, icicles, arches, canes, trees_mini,
trees_flat, stars, snowflakes, spinners, stakes, poles, floods, moving_heads, whole_house.

**3. Profile -> map.** The 18-name map is generated from the profile instead of written by hand. A missing role is dropped
and reported. With no matrix, lyrics go to the tree or are left out; they never land on an unsuitable prop.

**4. Dressing scripts read roles.** One small helper (`scripts/layout_roles.py`) answers "which models play this role?".
Existing flags keep working and win over the profile. With no profile, today's defaults apply, so current songs rebuild
the same.

**5. Skill split.** `youtube-to-sequence` (450 lines) becomes: a short pipeline for any layout; this house's notes (props,
map, gnomes); an examples file with the per-song stories. General lessons (no single-colour yard, faces only while
singing, no black on pixel faces, Normal not Max for whole-house rings) move into the short pipeline.

## Phases

Each ends with something testable. Stop after any phase and what exists is still useful.

| # | Build | Done when |
|---|---|---|
| 1 | `propose_layout_profile` (MCP tool + script) and the role helper | On ShowFolder3D the proposal agrees with at least 16 of the 18 map entries; every miss is listed for the user, none silent |
| 2 | Base layout in repo, profile -> map, no drive-path defaults in the base build | One song builds and renders on ShowFolderSample using only the repo and that folder |
| 3 | Core dressing scripts on roles: end fade, rings, shutdown, outline, faces, face backgrounds, moving heads, mini trees, arches | I Gotta Feeling rebuilds on ShowFolder3D with no unintended differences; the same scripts run on ShowFolderSample |
| 4 | Story pictures sized from the profile's grids | The same simple story is legible on a tall tree, a wide matrix and a small square one |
| 5 | Skill split and a "your first song" README page | A fresh clone with an unknown layout reaches a rendered preview by following the README only |

House-specific scripts (gnomes, Showstopper spinners, ornaments, pole flakes) are not converted. They depend on particular
submodels and stay as optional extras that skip when the prop is absent.

## Test layouts

- **ShowFolder3D** (232 models, 158 groups): nothing may change.
- **ShowFolderSample** (73 models, 64 groups, 5 models with faces): the main "someone else's house".
- **ShowFolder Basic** (25 models, 11 groups, 1 with faces): a small beginner show.
- **ShowFolderTest** (8 models, no groups): must give a sensible result or a clear message.
- Before calling it finished: one real layout from someone else, with their permission.

ShowFolderScott is too close to ShowFolder3D (242 models, same 164-group style) to prove anything.
All tests run on copies, never in the live folders.

## Risks

- **Names lie.** A "Matrix" can be a window; "Tree" can be a mega tree or a 50-pixel mini. Use type, grid size and
  position as well as the name, and always show the proposal before building.
- **No groups.** Many layouts have few. Do not edit the layout; give effects to each model, and offer groups as advice.
- **Grid shapes.** A 16-string tree cannot show art drawn for 32 columns. Set a minimum size per kind of picture and fall
  back to simple effects below it.
- **Heavy extras.** Lyrics and vocal separation are optional installs. Without them the build must still finish: beats
  and effects only, and say what was skipped.
- **xLights version.** Frame-series pictures need 2026.21 or later; check and say so early.
- **Public repo.** No purchased models, vendor sequences, songs, lyrics, addresses or personal paths in the base layout or
  examples.

## Decisions (author, 2026-12-19)

1. First audience: people with xLights and Claude Code already working. The README checks their setup; it does not teach
   installing xLights, Python or Docker.
2. A cut-down ShowFolderAI may be published as the base layout (only the base-build props; no controllers, addresses,
   network data or purchased models).
3. The author will ask a friend for a real layout for the final test.
