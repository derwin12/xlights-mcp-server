---
name: feedback-spinner-submodels
description: SS Spinners, Ornaments, ChromaFlakes, EFlake - use individual submodels, not submodel groups; vary which of the 5 props play; use effect fades
metadata:
  type: feedback
---

2026-12-02 (Pretty Baby v2): "i would rather not use the groups but look at using submodels more. they provide more
distinction and perhaps not do it on all 3 or 5 every time" - and asked whether we use the effects' fade in / fade out.

**Why:** the earlier passes put the same two SingleStrand chases on all spinners every bar and ignored most of the
321/292/18 submodels; nearly no fades, which looks hard on a slow song.

**How to apply:** `scripts/add_spinner_submodels.py` (stages per 2-bar block, new submodel set per section, fades).
Small centre submodels (Ornament Center Flake / Ring 1 Inner / Center Star - a few pixels) never alone: pair
with an outer part (Outer Ring / Petals) in the same move (user: "just the few pixels in the center").
Moves designed from the submodel geometry (spinner_designs.py: rings breathing, clock hand, firework chain,
weave, diamond walk ...) - user: "i like this variations", "i like the variety". Draw a prop's parts first
(draw_submodels.py) when designing for a new multi-submodel prop.
Flakes too (add_flake_submodels.py: ChromaFlakes + EFlake46). User 2026-12-02: "great improvements" - Pretty
Baby's main sequence now uses both passes; they are the default for every new song (video-to-house-show step 4).
Pole snowflakes (Pole N Sflake) and HFlakes are small - leave them as they are (user 2026-12-02), no submodel pass.
Don't target Group - Spinners / Spinner Arms / Rings etc. For other multi-submodel props, apply the same idea. Related: [[feedback-storybook-imagery]].
