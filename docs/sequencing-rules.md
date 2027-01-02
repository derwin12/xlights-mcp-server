# Sequencing rules

How we build these light show sequences: what looks good, what does not, and why. Read this before starting a song.
Most rules come from feedback on a real song, so each gives its reason. Break one when the song calls for it, and say so.

- **Part 1** applies to any house. **Part 2** is for the author's house. **Part 3** is the check before a song is done.
- How to run the tools is in the skills (`.claude/skills/`), not here.
- New feedback goes here first. Change the old rule instead of adding a second one that disagrees.

## Part 1: any house

### Colour
1. **Never the whole yard in one colour.** Give each prop its own shade, or a two-tone pair from one colour family.
   One colour everywhere felt monotonous, even when the movement was good.
2. **Each part of a section gets a different hue.** For example teal outline, pink trees, lavender arches.
3. **Every song gets its own palette**, taken from its video or story. Compare it with earlier songs and keep the main
   colours clearly different, so the shows do not blend together.
4. **Trading back and forth?** One colour family for the call, another for the answer.
5. **Christmas red and green are for Christmas songs only.** Other songs keep to their own palette.
6. **Two-tone text needs a bright second shade.** A dark one disappears and the word looks plain.

### Movement and effects
7. **A fresh mix for every song.** Do not copy the last song's prop effects, and do not leave the house rows (outline, arches, borders,
   spiral trees, floods, flat trees, stars) on the shared scripts' defaults: they made every song look alike. Plan them per song part
   and check with `scripts/compare_songs.py`.
8. **No favourite technique.** Layer ordinary effects, and use a shader only where it truly suits the moment.
9. **Prefer drawn scenes and animation to shaders** when both would work.
10. **Vary the simple things.** Chases should not always run left-right. Not every tree effect should be a spiral.
    Never fill a prop with the same On effect bar after bar; give it a move per section.
11. **Match the song's mood.** Gentle and classic songs get calm effects; quick, flashy shaders distract from them.
    Quiet parts of the song get less light and subtle effects across the whole house (`scripts/add_quiet_dim.py`).
12. **Match the song's subject across the whole yard.** In a storm song everything falls like rain and flashes on the
    thunder, not only the matrices.
13. **Neighbouring props take turns.** Pair them up or pass the move along, rather than all doing the same thing.
14. **Resting props keep a slow, quiet glow** in the busy parts, so taking turns does not leave holes in the yard. **In quiet parts, rest
    some props on purpose: almost dark, with only a gentle slow twinkle and a few white
    strobes over it** (`scripts/rest_props.py`; floods go fully off): keep the singer, the story and one or two moving things, then bring the
    props back in steps so the chorus feels big. Choose which ones rest, and vary it from song to song.
15. **Fade effects in and out**, especially on slow songs. Hard edges look harsh.
16. **No stray scraps.** A background that shows for a second or two looks like a mistake; merge it into the next one.

### Big moments
17. **Moving heads are an accent:** about 4 to 8 short moments, dark the rest of the time. **Use a different move each
    time**, and not the same set as the last song; tie some to the lyric (one head per weekday sung). Short blasts on a
    signature sound, such as a door knock, also work.
18. **Whole-house rings belong on single, clear hits.** Everything else must stay lit around the ring.
19. **If the lyric asks for something big, let the whole house do it.** On "shut it down" the lights go out from the
    roof to the yard.
20. **End with a fade of the whole house that follows the music:** short on a hard ending, but as long as the record's own
    fade-out (`add_end_fade.py --smooth --secs 7` keeps the colours; without it the house cuts to black). Moving heads stay out of the fade group:
    dimming their pan and tilt would swing the beams. On a quiet intro, fade up and finish before the first sung word.

### Pictures and stories
21. **Drawn pixel art, not emoji or smiley faces.**
22. **Every matrix and window has its own story.** Never copies of each other.
23. **Change the scene as the song goes on.** The same jumping figure all song gets old,
    and so does one scene held through the last 30 seconds: give the ending its own build-up.
24. **Time pictures to the words.** One clear, large picture per idea, with the key word shown big.
25. **Echo the music video** where it has something memorable.
26. **Draw things people recognise at a glance.** A plain blob of colour does not read. Avoid body parts and
    ball-on-a-stick shapes, which can look wrong on a family display.
27. **Black is an unlit pixel.** Dark hats, animals and outlines vanish or turn spooky. Use grey or colour.
    Dark hair on a singing face is fine, because the background behind it is lit.
28. **Show actions from a natural direction.** A drink pours in from a bottle at the top or side; it does not just rise.
29. **Only about half of a round tree faces the street.** Stack letters vertically or use very short words, never
    spell a word one letter at a time, and keep
    objects to half the tree's width. No dark box behind a figure: the background runs up to its own outline.
    People on a tree stand its full height, head to foot; a giant face filling the tree was tried and rejected. Their guitars have one
    solid neck (no frets or hand across it), and they keep their own colours (no pop-art colour flips on trees). A Christmas tree is the exception: make the whole cone the tree, with boughs,
    garlands and baubles all the way round. A small one drawn in the middle looks lost.

### Singing faces and lyrics
30. **Drawn faces, styled to match the singer in the video.** Photo faces, flat cartoons, 8-bit faces and caricatures
    were all tried and rejected.
31. **Faces show only while someone sings.** Bulbs fade out; a matrix switches to scenes during longer gaps.
    The same goes for drawn singers: the mouth follows the lyric track, and an instrumental part shows the players.
32. **Put a dim background behind a matrix face**, in the song's colours and dark enough that the face stands out.
33. **Give each singing prop its own colours.** Left alone, they all come out white.
34. **Split the voices.** Different singers get different props, and a call and response is shared between them.
35. **Hold a long note for as long as it is sung**, and make a repeated word blink so it does not look like one long word.

## Part 2: the author's house (ShowFolder3D)

1. **Music video on the left garage door, its own story on the right.** With no usable video, **the right door tells
   the complete story** and the left door adds complementary details, so a display with only one matrix still makes
   sense. Every word, full counts (all five rings) and all the main characters go on the right. No words on the left:
   it shows the neighbouring view. Only extras (presents on a belt, snow) may cross. Example: `sns_garage.py`.
2. **Upper windows and Seeds:** slow, song-long window scenes of their own.
   **Mini matrices:** a new idea for every song. Two figures passing a ball over the wall has been used too often.
3. **Gnomes:** Nelly sings female parts, Nellis sings male parts. Colour their parts to suit the song, with the brim
   matching the hat. Light one brim at a time. Never change the shared face settings for one song.
4. **Bulbs:** yellow is the female voice, blue is the male voice, red and green sing along. On a solo singer's
   own lines only one bulb sings (plus her gnome); the other bulbs join on the hook.
   **TV-Right** is the lyric matrix: the words go on it one at a time, on every song with lyrics.
5. **Mega trees and mini trees:** keep Galaxy swirls, Pinwheels, Curtain reveals, stacked 3D Bars rings rolling down, and plain falling snow (Snowflakes or
   Snowstorm over a wash) and the Tendril squiggle off them. They are overused. A snow lyric gets a drawn snowflake, not a flurry.
   Accents on a tree scene: not a white Shockwave ring every time. Take turns with the user's own tree moves - quick
   Fill Up wipes, Shape bursts (circle / hexagon / ellipse), 3-blade Fans, Warp water drops, Morph sweeps.
   The second tree uses swapped colours, so it is not a copy.
6. **Spinners and ornaments:** use single submodels, not groups. Only some play at once, and tiny centre parts never
   play alone. **The middle showstopper spinner (SS Spinner M) has its own part**, not a copy of the left and right ones:
   other submodels and other moves in the same song colours (`add_spinner_submodels.py` does this).
7. **Flat trees** work in neighbouring pairs: 1+2, 3+4, 5+6.
8. **Pixie poles:** no VU meters and no plain washes. **Icicles:** no wave effects; use a different look per song part (`add_icicle_looks.py`
   has 15 besides the waves), not the same few in every song.
9. **Do not leave these dark:** candy canes, presents and 3D cubes, mini trees, spiral trees, mega stars, and the wreath (Wreath-Inner and
   Wreath-Outer; even a simple twinkle will do). `scripts/find_dark_props.py` lists what was missed.
10. **3D cubes** can spell a four-letter word, or a two-letter word on 1+2 and again on 3+4. Under heavy drums they can be
    drums themselves (`cube_drums.py`), and the yard hits with the drums even when the part is still a verse.
    **A drum beat people know is played by the yard from its first hit, intro included** (`drum_hits.py`; `nyd_drums.py`: kick hops over the
    arches, snare flashes white). Resting props must not take the movement out of the first minute: something always travels. But not everything at
    once: the opening builds, a few rows joining every 2 to 4 bars. **A solo is featured by a small instrument layered over the scene**
    (never one that fills the tree) and by props that light on its notes.
11. **Showstopper mini tree:** no pictures or story scenes. Two versions were tried and scrapped.
12. **Moving heads:** white (user 2026-12-23: "go back to white"). Bright orange, yellow and ice blue (the wheel's cyan) only
    when the user asks for colour.
13. **Whole House w Matrix (last group)** stays the last row. Its rings use the Normal blend; Max blacks out the house.
14. **Halloween songs:** orange, purple, toxic green, moon yellow and ghost white. Recolour the Christmas props and tell
    spooky stories.
15. **Names:** `Artist - Title (2026)`, with the year always included and no apostrophes. Never overwrite an older version.
16. **Video effects:** Duration Treatment `Normal No Blue`, so an effect that runs past the end of its video goes dark, not blue.

**Projector backdrops** (wall and lower roof, mp4 for an FPP remote)
- Name the mp4 exactly like the song's mp3. Finished files go in `Projection/For FPP`.
- No information messages (radio station, show times) on the roof. Before-show loops use plain Christmas scenes: snow, greenery, bulbs.

## Part 3: before calling it done

**Lyrics and sound**
- [ ] Words compared with a second lyrics source. Automatic transcription mishears some every time.
- [ ] Held notes last as long as the voice does.
- [ ] Swear words removed from both the words and the sound.
- [ ] Loudness in line with the other songs, about -8 to -12 LUFS.
- [ ] The song stops where the music stops, not where the video file does.

**Sequence**
- [ ] The reference check reports no mismatches and no missing pictures. A solid red prop usually means a missing one.
- [ ] No prop is dark all song unless that was the plan, and some props rest in the quiet parts.
- [ ] End fade in place, whole-house group still last.
- [ ] Anything changed by hand in xLights is still there after a rebuild.

**Review render**
- [ ] Watched at the hooks, the quiet parts and the ending, not just one frame.
- [ ] Words and pictures can be read from the street view.
- [ ] Saved as a new version. Never overwrite the video being watched.

**YouTube**
- [ ] Every prop is in frame on both sides.
- [ ] No street name can be read on the road. Brighten a frame to check.
- [ ] The description matches what is really in the sequence.
- [ ] Uploaded only when the author says so, as private.

**Changing many sequences at once:** say what will change, do one, let the author check it, then do the rest.
