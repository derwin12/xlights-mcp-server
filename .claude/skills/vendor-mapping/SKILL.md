---
name: vendor-mapping
description: Plan the best mapping of a purchased/vendor xLights sequence (.zip or .xsqz that includes the vendor's xlights_rgbeffects.xml) onto any show layout, and write a mapping summary - which vendor prop, group or submodel should drive each layout prop, why, what has no home and what stays dark. Use when asked to map, import or remap a vendor sequence, compare a vendor layout with a show folder, or improve an existing mapping.
---

# Vendor mapping

Works for any layout. Nothing in the scripts may name a prop of a particular show; layout-specific
choices go in an overrides file next to the output, never in the code.

## Before you start

- Python 3.10 or newer with `lxml` (`python -m pip install lxml`). Nothing else for the plan.
- Ask for the vendor package and the xLights show folder if they were not given. Write output next to where
  the user is working (`mappings/<song>`), not inside the skill folder or the show folder.
- The preview step also needs xLights open with automation allowed, and it adds a sequence and the vendor's
  media to the show folder. Tell the user that, and suggest a copy of the show folder, before the first run.

## Run

```
python -I "<skill folder>/scripts/map_vendor.py" "<vendor.zip>" "<show folder>" --out "mappings/<song>"
```

Read-only for the show folder and the zip. Several sequences in one package: add `--sequence "<part of the name>"`.
 Writes `mapping.html` / `mapping.md` (report) and `mapping.json`.

## How it decides

Steps run in this order and earlier matches win.

```text
0. Clean up      vendor prop without effects or on ignore_sources -> leave out
                 layout prop inactive, shadow, picture or null -> skip and list
                 helper (no controller, outside the main layout view, in no group: a yardstick) -> skip
1. Override      "rows" in the overrides file -> use it ("sets" is applied in step 7)
2. Same name     and a related prop type -> map it (group, prop or submodel)
                 list numbers ignored ("18 Swirl Right" = "Swirl Right"); + & and = both together,
                 so "Trees + Stars" (trees with their stars) is never "Tree Stars" (only the stars)
3. Moving head   "movers": "straight" -> head n to head n, dimmer to dimmer, shutter to shutter
                 otherwise only when the channel order is identical
4. Whole house   -> same place in the master view first: a vendor background (its row is above most others) only goes
                    to a background group, one drawn over everything only to an "Override"/"last" group (known from
                    the name, else from where the group sits in the show folder's own sequences); then
                    the layout group that covers and leaves out the most similar prop types;
                 drawn under or over the other rows as the vendor did
   Area groups   a part of the display, whatever props stand there, not a group of one prop type:
                    yard  = 3+ kinds of prop, no house lights (roofline, icicle, window, vertical), 25%+ of the yard
                    house = 3+ kinds, 90%+ of the house lights, 5-50% of the yard (props hung on the house)
                 a house area only goes to a house area in the step above; areas left without a home pair by
                 rank, biggest with biggest, same left/right words ("ALL Yard" -> "Group - Whole Yard"):
                 displays hang different props on the house, so shares of the yard differ for the same area
5. House lines   vertical -> vertical, horizontal -> horizontal, house outline -> outline, whatever mix of edges,
                 gutters and windows the groups hold; props covered that way do not get the same effects twice
                 Every line is also measured (end points, bends): an upright line never drives a level
                 one of another type, so railings never follow house verticals
6. Faces         a matrix is a matrix first, even when it sings; a prop with a mouth is a singer and only takes
                 singing effects; a face without a mouth (a hair ribbon) is a part of a singer, never a screen
7. The rest      cluster like props into sets and score every pair:
                 type .30, name .22, shared submodels .22, size/shape/count .16, model type .10
                 + exact name, alias, 8+ shared submodels (same product)
                 Type follows the model, not only the name: a "Tree Flat" of 800+ pixels is a mega tree;
                 "Tree Trunk" / "Tree Branches" (a wrapped real tree) are no tree model.
                 An inverted (upside-down) tree is its own kind, never a stand-in for a mega tree.
                 A sphere, arch, candy cane or circle model stays that shape even when named "tree" ("TREE SPHERE").
                 Trees never stand in for presents (or presents for trees).
                 A small non-matrix model named for a matrix and something after it is that thing
                 ("Matrix L Candy Cane" is a cane; "Window Frame Matrix" stays a matrix).
                 A group of "default" submodels (every pixel) is a group of whole props
                 A group named for the prop type ("ALL ARCHES") is the props, not an "arch" part
                 - unrelated type, few of its effects would fit
                 a. unused vendor set, .42+ -> its best home
                 b. layout set still empty, .24+ -> reuse the best vendor set
                 c. nothing good enough -> no mapping of its own
8. Rows          singers: share the voices, same name, colour or male/female first, with a face the prop has
                 group -> group (no group: prop by prop); halves by position (odd/even, left/right,
                 inside/outside, top/bottom); single props left to right; submodels like to like
                 Fewer layout props than vendor props: picks spread from the first to the last, so none
                 at the ends is left out (5 bulbs from 8 floods take 1, 3, 5, 6, 8)
                 A vendor prop with no home of its own still lends its parts to free submodels of the
                 same kind of prop; empty submodels (headings in the list) never get effects
                 Groups of parts are compared by what they hold, on both sides: "Spiral X - Spiral Big GROUP"
                 goes to "Group - Spiral X - Spiral Big" (prop name and group/all words set aside)
                 and, once there, is not also spread as a similar part over other props, even if they go dark
                 The prop name comes off the front as a whole, so a part named with the prop's own words keeps
                 them ("Spiral X NSR (Tree) - Front Spiral GROUP" -> "front spiral", not "front"); without the
                 layout's group it lands on the same-named submodel of each of the layout's props
                 A part alias ("Showstopper Spinner/60 Center Rings") counts only for a vendor prop that shares a
                 word with the prop it names: a wreath's "Center Rings" does not follow a spinner's alias
9. Mixed group   left over ("Trees + Stars") -> a layout group with a similar mix, else "no home"
                 A part or two among whole props ("All Stars" with a wreath's star) does not matter,
                 and props may be shared with the single groups: the mixed group draws underneath
10. Report        confidence (high .72+, medium .50+, else low), unused effects, unlit props
```

## Review, then override

Give the user the share of vendor effects placed and the number of layout props with their own mapping: a
Halloween package on a Christmas layout should leave a lot without a home, and that is right. Never force a
poor match to raise the number.

Read the report as a sequencer would. Look hardest at `low` confidence rows, the biggest entries under
"Vendor effects with no home", and the notes. Ask the user only about real choices. Record answers in
`mappings/<song>/overrides.json` and rerun with `--overrides`:

```json
{"sets": {"<layout prop or group>": "<vendor prop or group>"},
 "rows": {"<layout target>": "<vendor source>"},
 "skip_targets": ["<layout target>"],
 "ignore_sources": ["<vendor prop to leave out>"],
 "voices": {"<singing prop>": "female or male"},
 "movers": "straight"}
```

Settings for every song on a show go in `show_mapping.json` in the show folder, with the same keys; a song's own
overrides win. `voices` pairs singers with the vendor's male and female ones ("Singing Tree Female") when the names
do not say it. Ask the user which singer is which; never guess it from a first name.

`"movers": "straight"` maps head n to head n and dimmer/shutter strings by function, with no conversion.
Without it, heads with a different channel order are left out. Say plainly when the channel order differs.

## See it in xLights

```
python -I "<skill folder>/scripts/build_preview.py" "<vendor.zip>" "<mapping.json>" "<show folder>" \
       "<new sequence name>" "<preview vN.mp4>" [--audio "<song.mp3>"]
```

Needs xLights open on that show folder with no sequence open (other sessions may be using it). It writes the
`.xmap`, makes a new sequence, lists every target prop in it, imports, compares effect counts with the plan,
renders and exports the house preview. It refuses to overwrite: use a new name for each version.

- After the import the `finish` step gives singers a face they have, stores the vendor's picture faces (with their
  pictures) in the sequence so screens keep the singer after a reopen, and makes a single vendor prop that drives a
  group draw in full on every prop of it. With the `.xmap` by hand, tick "Convert Render Style" in the import window.
- Targets are listed first because the importer silently ignores props that are not in the sequence yet.
- Read the `VERIFY` lines, then look at frames of the video before calling it good.
- Use the vendor's song when the package has one; copy it to the show's audio folder first.

Importing copies the vendor's media into the show folder.

## Known limits

- Moving heads that use raw DMX effects map by default only when the channel order is identical.
- Singers get a face the prop really has (`finish` step); picture faces on matrices are not converted and may be blank.
- Packages without an `.xsq` and the vendor's `xlights_rgbeffects.xml` are refused.
- Effects on single nodes of a strand (e.g. a dimmer string) are not carried over.
- The vendor's song is often missing from the package; without it the result is a silent animation.

## After changing the scripts

```
python -I "<skill folder>/scripts/self_test.py" <vendor zips...>
```

Maps each sequence onto its own vendor layout. Expect 95-100% and almost no mismatches. This checks parsing,
exact names and layering; it does not prove the fuzzy matches, so also reread a real report.

Also map at least one song onto a different vendor's layout, and grep the word lists for anything that only
exists in the layout you are tuning on. Word lists hold general prop vocabulary, never one show's names.
