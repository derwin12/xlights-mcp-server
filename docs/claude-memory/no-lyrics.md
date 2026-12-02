---
name: feedback-no-lyrics
description: Never write out song lyrics (chat, code comments, docstrings) - reference single hook words only; check lyrics against lrclib by numbers
metadata:
  type: feedback
---

2026-12-02 (Mr. Brightside): the user pointed out "you cant recite the lyrics" (a reply was blocked by content
filtering). Scenes and notes key off single hook words (e.g. 'cage', 'jealousy', 'brightside') taken from the
sequence's timing data; lyric checks against lrclib / Genius are reported as numbers (similarity, lines matched,
offsets), never as text.

**Why:** reproducing lyrics gets output blocked and is not wanted.

**How to apply:** docstrings describe scenes by hook word; never print words.json / fixed.json / lrclib text to the
console - filter to the needed words and times. Related: [[feedback-storybook-imagery]].
