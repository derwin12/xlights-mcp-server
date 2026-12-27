"""What each playlist song shows: see projection_show.py. No lyrics here, only single cue words."""
import json
from pathlib import Path

R, G, B, Y, P, C, O, W, V = (232, 28, 40), (24, 170, 70), (40, 90, 240), (255, 200, 60), (255, 70, 170), (60, 210, 245), (255, 130, 30), (235, 240, 255), (150, 70, 235)

SONGS = {
    "alvin": dict(
        seq="Alvin and the Chipmunks", media="ALVIN and THE CHIPMUNKS CHRISTMAS SONG.mp3", secs=141.5, lyrics=["Group", "Alvin", "Theo", "Dave", "Simon"], end=138,
        cols=[(236, 36, 52), (40, 104, 236), (36, 176, 84), (255, 206, 70)], cues={"christmas*": "pine", "toy*": "gift", "plane*": "plane", "loop*": "plane", "hula": "hoop", "hoop": "hoop", "late": "clock",
                                                                                "hurry": "clock", "time*": "clock", "cheer": "star"},
        plan=[(0, "village", "snow", None, "gift", "sway"), (17, "snow", "snow", "chipmunk", "chipmunk", "hop"), (46, "green", "dark", "chipmunk", "gift", "hop"),
              (56, "bokeh", "keys", "chipmunk", None, "hop"), (84, "eq", "floor", "chipmunk", "chipmunk", "hop"), (102, "snow", "snow", "chipmunk", "pine", "hop"),
              (124, "bokeh", "floor", "chipmunk", "chipmunk", "parade")]),
    "undersea": dict(
        seq="Under the Sea - Little Mermaid", media="Under the Sea - Little Mermaid.mp3", secs=195.2, lyrics=["Main Vocal"], end=192,
        cols=[(20, 200, 210), (255, 120, 90), (255, 226, 90), (240, 90, 200)], cues={"sun": "sun", "crab": "crab", "fish": "fish", "turtle": "turtle", "star": "star"},
        plan=[(0, "sea", "deep", "seahorse", "fish", "swim"), (20, "sea", "sand", "crab", "turtle", "swim"), (48, "sea", "sand", "jelly", "crab", "hop"), (68, "sea", "deep", "crab", "fish", "swim"),
              (104, "sea", "sand", "fish", ("crab", "seahorse"), "hop"), (122, "sea", "waves", "crab", "jelly", "sway"), (144, "sea", "sand", "seahorse", ("fish", "turtle"), "swim"),
              (166, "sea", "floor", "crab", ("crab", "jelly", "seahorse"), "hop")]),
    "babyshark": dict(
        seq="Baby Shark EDM", media="Baby Shark EDM.mp3", secs=91.2, end=89.5, size=32,
        cols=[(255, 224, 30), (255, 60, 150), (0, 120, 255), (0, 220, 180)],
        plan=[(0, "sea", "deep", "shark", None, "hop"), (12, "sea", "deep", "shark", "shark", "swim"), (30, "swirl", "waves", "shark", "fish", "swim"), (36, "eq", "floor", "shark", "shark", "hop"),
              (55, "rays", "waves", "shark", "shark", "swim"), (74, "eq", "floor", "shark", ("shark", "crab"), "hop")]),
    "chipmunk2": dict(
        seq="Chipmunk Song Christmas Don t Be Late w", media="Chipmunk Song Christmas Don t Be Late w .mp3", secs=140.4, lyrics=["Group", "Alvin", "Theo", "Dave", "Simon"], end=138,
        cols=[(24, 150, 96), (255, 92, 60), (120, 190, 255), (250, 232, 150)], cues={"christmas*": "bell", "toy*": "gift", "plane*": "plane", "loop*": "plane", "hula": "hoop", "hoop": "hoop",
                                                                                  "late": "clock", "hurry": "clock", "cheer": "ribbon"},
        plan=[(0, "snow", "snow", "snowman", "pine", "sway"), (12, "village", "snow", "chipmunk", "light", "sway"), (47, "aurora", "ice", "chipmunk", "chipmunk", "hop"),
              (64, "green", "keys", "chipmunk", None, "hop"), (96, "bokeh", "dark", "chipmunk", "bauble", "sway"), (107, "snow", "snow", "chipmunk", ("chipmunk", "snowman"), "parade")]),
    "firsttime": dict(
        seq="Frozen - For the First Time in Forever", media="Frozen - For the First Time in Forever.mp3", secs=223.0, audio="Frozen - For the First Time in Forever.mp3",
        lyrics=["Lyrics Anna", "Lyrics Elsa"], end=222, cols=[(90, 200, 140), (250, 120, 180), (255, 214, 110), (70, 130, 220)],
        cues={"window*": "door", "door*": "door", "gate*": "door", "plates": "star", "chocolate": "heart", "night": "moon", "love": "heart", "crown*": "crown", "ball*": "crown"},
        plan=[(0, "day", "grass", "castle", "sunflower", "sway"), (35, "day", "grass", "door", "sunflower", "hop"), (62, "bokeh", "floor", "castle", "crown", "hop"), (100, "rays", "floor", "heart", "sunflower", "hop"),
              (136, "snow", "ice", "icepalace", "flake", "sway"), (166, "aurora", "ice", "crown", "flake", "sway"), (184, "day", "grass", "castle", ("sunflower", "heart"), "hop")]),
    "letitgotrap": dict(
        seq="Frozen - Let it go - Trap Mix", media="Let it go - Trap Mix.mp3", secs=172.0, end=171,
        cols=[(0, 190, 255), (90, 60, 255), (230, 250, 255), (190, 90, 255)],
        plan=[(0, "aurora", "ice", "flake", None, "sway"), (18, "eq", "floor", "icepalace", "flake", "hop"), (30, "snow", "snow", "crown", "snowman", "sway"), (44, "swirl", "ice", "flake", "flake", "swim"),
              (56, "eq", "floor", "icepalace", "crown", "hop"), (86, "night", "snow", "moon", "pine", "sway"), (100, "swirl", "floor", "flake", "flake", "hop"), (114, "aurora", "ice", "icepalace", "flake", "swim"),
              (128, "eq", "floor", "crown", ("flake", "crown"), "hop"), (150, "rays", "waves", "icepalace", "flake", "swim")]),
    "pursuit": dict(
        seq="Frozen - Royal Pursuit", media="Frozen - Royal Pursuit.mp3", secs=58.1, end=51, cols=[(30, 60, 200), (200, 225, 255), (110, 90, 230), (255, 90, 60)],
        plan=[(0, "night", "snow", "icepalace", "pine", "sway"), (14, "snow", "snow", "horse", "pine", "hop"), (22, "aurora", "ice", "horse", "horse", "swim"), (29, "swirl", "ice", "flake", "horse", "swim"),
              (44, "snow", "snow", "icepalace", "flake", "sway")]),
    "showyourself": dict(
        seq="Frozen 2 - Show Yourself", media="Frozen 2 - Show Yourself.mp3", secs=261, lyrics=["Main Vocals"], end=258, cols=[(20, 90, 220), (170, 240, 255), (200, 100, 255), (255, 130, 200)],
        cues={"door*": "door", "home": "house", "friend": "heart", "river": "boat", "star": "star"},
        plan=[(0, "night", "deep", "flake", None, "sway"), (28, "aurora", "deep", "horse", "flake", "sway"), (60, "snow", "ice", "icepalace", "flake", "swim"), (86, "aurora", "ice", "icespirit", "flake", "swim"),
              (110, "swirl", "waves", "flake", "icespirit", "hop"), (143, "night", "ice", "icepalace", "flake", "sway"), (165, "aurora", "deep", "horse", "icespirit", "sway"), (181, "rays", "ice", "icespirit", "flake", "hop"),
              (210, "swirl", "waves", "icepalace", "icespirit", "swim"), (235, "aurora", "ice", "flake", "crown", "sway")]),
    "hippo": dict(
        seq="I Want a Hippopotamus for Christmas SS", media="I want a Hippopotamus for Christmas.mp3", secs=156.7, lyrics=["Lyrics"], end=153, size=32, cols=[(170, 120, 240), (255, 110, 160), (255, 220, 110), (40, 170, 120)],
        cues={"santa*": "santa", "chimney": "chimney", "door": "door", "garage": "house", "roses": "rose", "toy*": "gift", "crocodiles": "croc", "christmas*": "pine", "feed": "cookie"},
        plan=[(0, "village", "snow", "gift", "pine", "sway"), (8, "snow", "snow", "hippo", "gift", "hop"), (26, "stripes", "dark", "hippo", "hippo", "hop"), (54, "green", "snow", "hippo", "bauble", "hop"),
              (68, "bokeh", "floor", "hippo", "hippo", "parade"), (96, "village", "snow", "hippo", "gift", "hop"), (114, "stripes", "floor", "hippo", ("hippo", "trumpet"), "hop"), (140, "snow", "snow", "hippo", "hippo", "parade")]),
    "unknown": dict(
        seq="Into The Unknown - Panic", media="panic-at-the-disco-into-the-unknown-from-frozen-2.mp3", audio="*", secs=195.8, lyrics=["Lead"], end=194, cols=[(90, 40, 200), (0, 200, 220), (255, 80, 160), (30, 60, 160)],
        cues={"voice": "mic", "door*": "door", "wall*": "door"},
        plan=[(0, "night", "deep", "moon", None, "sway"), (14, "aurora", "ice", "ghosteyes", "pine", "sway"), (40, "eq", "floor", "icespirit", "flake", "hop"), (62, "night", "snow", "leaf", "pine", "sway"),
              (88, "swirl", "floor", "icespirit", "icespirit", "hop"), (112, "aurora", "deep", "horse", "flake", "swim"), (140, "swirl", "waves", "icespirit", "horse", "swim"), (165, "eq", "floor", "icespirit", ("flake", "icespirit"), "hop")]),
    "tacos": dict(
        seq="Its Raining Tacos", media="Its Raining Tacos.mp3", secs=97.4, lyrics=["Lyrics"], end=95, size=31, cols=[(255, 180, 40), (60, 190, 80), (240, 60, 50), (60, 150, 255)], rain="taco",
        cues={"cheese": "cheese", "sleigh": "sleigh", "tree": "pine", "bells": "bell", "christmas*": "ribbon"},
        plan=[(0, "day", "grass", "taco", "taco", "hop"), (16, "swirl", "floor", "taco", "taco", "hop"), (31, "day", "grass", "taco", "cactus", "hop"), (46, "rays", "floor", "taco", "taco", "parade"), (58, "day", "waves", "taco", "taco", "swim"),
              (74, "eq", "floor", "taco", ("taco", "cactus"), "hop")]),
    "jinglechip": dict(
        seq="Jingle Bells - Chipmunks", media="Jingle Bells - Chipmunks.mp3", secs=157.2, lyrics=["Lyric Track 1"], end=153, cols=[(200, 30, 60), (250, 214, 90), (30, 140, 90), (120, 200, 255)],
        cues={"snow": "flake", "sleigh": "sleigh", "tree*": "pine"},
        plan=[(0, "village", "snow", "bell", "bell", "sway"), (7, "snow", "snow", "chipmunk", "horse", "parade"), (27, "night", "snow", "bell", "bell", "hop"), (44, "village", "snow", "chipmunk", "horse", "swim"), (68, "green", "dark", "chipmunk", "bell", "hop"),
              (86, "snow", "ice", "chipmunk", ("horse", "chipmunk"), "parade"), (118, "stripes", "floor", "bell", "chipmunk", "hop"), (138, "village", "snow", "chipmunk", "horse", "swim")]),
    "mashup": dict(
        seq="Kids Movie Mashup Track", media="mashup-track no tune in.mp4", secs=272.8, end=271, cols=[(230, 40, 40), (255, 205, 40), (30, 130, 240), (120, 60, 220)],
        plan=[(0, "snow", "snow", "star", "flake", "sway"), (16, "day", "dark", "racer", "racer", "swim"), (40, "rays", "waves", "hero", "hero", "hop"), (56, "day", "floor", ("cowhat", "rocket"), "alien", "hop"), (72, "bokeh", "floor", "monster", "monster", "hop"),
              (87, "day", "sand", "snowman", "palm", "sway"), (96, "swirl", "floor", "troll", "troll", "hop"), (104, "sea", "sand", "crab", "fish", "swim"), (124, "sea", "deep", "fish", "bluefish", "swim"), (142, "day", "waves", "palm", "boat", "swim"),
              (161, "rays", "grass", "ogre", ("ogre", "dragon"), "hop"), (184, "day", "grass", "lion", ("giraffe", "elephant"), "parade"), (200, "aurora", "ice", "flake", "horse", "sway"), (224, "night", "keys", "piano", None, "hop"),
              (246, "night", "floor", "firework", "star", "hop")]),
    "rudolphptx": dict(
        seq="Rudolph The Red Nosed Reindeer - Pentatonix", media="Pentatonix - Rudolph The Red Nosed Reindeer.mp3", secs=159.8, lyrics=["Male Voice", "Female Voice"], end=157, size=31,
        cols=[(255, 40, 40), (255, 180, 60), (20, 70, 180), (0, 150, 120)], cues={"santa*": "santa", "sleigh*": "sleigh", "christmas*": "pine", "history": "star"},
        plan=[(0, "night", "snow", "reindeer", None, "hop"), (22, "snow", "snow", "reindeer", "reindeer", "hop"), (46, "village", "snow", "reindeer", "pine", "hop"), (70, "eq", "floor", "reindeer", "reindeer", "hop"), (88, "aurora", "ice", "reindeer", "reindeer", "parade"),
              (109, "swirl", "floor", "reindeer", ("reindeer", "bauble"), "hop"), (133, "eq", "floor", "reindeer", "reindeer", "parade")]),
    "imperial": dict(
        seq="The Imperial March - Celldweller", media="Celldweller - The Imperial March.mp3", secs=188.6, end=176, size=32, cols=[(255, 20, 30), (120, 140, 200), (40, 70, 220), (255, 90, 30)],
        plan=[(0, "warp", "dark", "fighter", None, "hop"), (10, "warp", "dark", "fighter", "fighter", "swim"), (27, "eq", "floor", "trooper", "trooper", "hop"), (64, "warp", "dark", "saber", "saber", "hop"), (81, "rays", "floor", "trooper", "trooper", "parade"),
              (102, "eq", "floor", "saber", ("trooper", "saber"), "hop"), (130, "warp", "dark", "fighter", "fighter", "swim"), (145, "rays", "floor", "saber", "trooper", "parade"), (166, "warp", "dark", "fighter", None, "hop")]),
    "lionking": dict(
        seq="The Lion King - Circle Of Life", media="The Lion King - Circle Of Life.mp3", secs=239.4, beats="Tempo", lyrics=["Main Lyrics"], end=236, size=33, cols=[(255, 120, 20), (255, 200, 60), (200, 40, 40), (120, 60, 160)],
        cues={"sun": "sun", "love": "heart", "circle": "sun"},
        plan=[(0, "dawn", "grass", "sun", "acacia", "sway"), (26, "dawn", "grass", "bird", "acacia", "sway"), (52, "day", "grass", "giraffe", ("elephant", "giraffe"), "swim"), (75, "day", "grass", "elephant", "bird", "swim"), (97, "dawn", "grass", "lion", ("lion", "acacia"), "sway"),
              (138, "night", "grass", "moon", "acacia", "sway"), (166, "dawn", "grass", "bird", ("giraffe", "elephant"), "parade"), (187, "rays", "grass", "lion", ("elephant", "giraffe", "lion"), "sway"), (215, "dawn", "grass", "sun", ("lion", "acacia"), "sway")]),
    "dory": dict(
        seq="Unforgettable - Sia - Finding Dory", media="Unforgettable - Sia - Finding Dory.mp3", secs=198.9, beats="New Timing", lyrics=["Lyrics"], end=196, size=32, cols=[(20, 80, 230), (255, 215, 40), (0, 180, 190), (150, 110, 255)], cues={"love": "heart"}, beat=0.9,
        plan=[(0, "sea", "deep", "bluefish", None, "sway"), (26, "sea", "deep", "bluefish", "jelly", "sway"), (56, "sea", "sand", "bluefish", "bluefish", "swim"), (88, "sea", "deep", "jelly", "turtle", "swim"), (116, "sea", "sand", "bluefish", "shell", "sway"),
              (138, "sea", "deep", "bluefish", ("bluefish", "seahorse"), "swim"), (172, "sea", "sand", "bluefish", "jelly", "sway")]),
    "older": dict(
        seq="When I Am Older - Frozen II", media="When I Am Older - Frozen II.mp3", secs=111.5, lyrics=["Lyrics"], end=108, size=31, cols=[(230, 110, 40), (120, 50, 170), (255, 200, 80), (40, 130, 120)], cues={"dark": "moon", "world": "sun"},
        plan=[(0, "night", "leaves", "ghosteyes", "ghosteyes", "sway"), (15, "leaffall", "leaves", "snowman", "leaf", "hop"), (30, "leaffall", "leaves", "snowman", "ghosteyes", "hop"), (50, "bokeh", "leaves", "leaf", "snowman", "hop"), (68, "night", "leaves", "ghosteyes", "leaf", "swim"),
              (78, "leaffall", "leaves", "snowman", ("leaf", "ghosteyes"), "hop"), (97, "swirl", "leaves", "snowman", "leaf", "hop")]),
    "grinch": dict(
        seq="Youre A Mean One Mr Grinch - Grinch Soundtrack", media="The Grinch Soundtrack  Youre A Mean One Mr Grinch.mp3", audio="*", secs=109, lyrics=["Main Lyrics"], end=105, size=32, cols=[(110, 220, 40), (230, 20, 40), (250, 250, 240), (20, 110, 60)],
        cues={"banana": "banana", "crocodile": "croc", "cactus": "cactus", "heart*": "heart", "door*": "door", "sleigh": "sleigh"},
        plan=[(0, "village", "snow", "meanie", "house", "hop"), (18, "stripes", "dark", "meanie", "gift", "hop"), (32, "swirl", "floor", "meanie", "meanie", "hop"), (46, "green", "snow", "meanie", "bauble", "hop"), (62, "night", "snow", "meanie", "house", "sway"),
              (77, "stripes", "floor", "meanie", ("meanie", "gift"), "parade"), (92, "swirl", "floor", "meanie", "heart", "hop")]),
    "peanuts": dict(
        seq="Peanuts_Linus_and_Lucy", media="Vince-Guaraldi-Trio-Linus-And-Lucy.mp3", secs=184.5, end=180, size=31, cols=[(255, 214, 60), (240, 70, 60), (60, 160, 240), (250, 140, 60)],
        plan=[(0, "snow", "keys", "beagle", None, "hop"), (29, "snow", "snow", "piano", "beagle", "hop"), (44, "bokeh", "keys", "beagle", None, "hop"), (70, "night", "floor", "piano", ("beagle", "bird"), "hop"), (101, "village", "snow", "beagle", ("pine", "note"), "hop"),
              (116, "stripes", "keys", "beagle", None, "hop"), (139, "snow", "ice", "piano", ("beagle", "bird"), "swim"), (160, "bokeh", "floor", "beagle", ("beagle", "note"), "hop")]),
    "encanto": dict(
        seq="What Else Can I Do - Encanto", media="What Else Can I Do - Encanto.mp3", secs=179.5, lyrics=["Isabela", "Mirabel"], end=176, size=31, cols=[(200, 60, 200), (255, 120, 60), (50, 190, 120), (255, 210, 80)], rain="petal",
        cues={"cactus*": "cactus", "roses": "rose", "rows": "rose", "river": "boat", "smile": "heart", "jacarandas": "blossom", "palm": "palm", "tabebuia": "blossom"},
        plan=[(0, "curtain", "dark", "rose", "flower", "sway"), (20, "day", "grass", "cactus", "flower", "hop"), (46, "swirl", "grass", "flower", "cactus", "hop"), (68, "rays", "floor", "blossom", "flower", "hop"), (92, "day", "grass", "palm", ("cactus", "flower"), "hop"),
              (124, "swirl", "waves", "flower", "butterfly", "swim"), (142, "rays", "grass", "cactus", ("flower", "blossom", "rose"), "hop")]),
    "friend": dict(
        seq="Youve Got a Friend in Me - Randy Newman", media="Youve Got a Friend in Me.mp3", secs=124.2, lyrics=["Main Vocal"], end=120, size=31, cols=[(60, 140, 230), (255, 225, 80), (190, 60, 50), (110, 200, 80)], cues={"love": "heart", "road": "racer", "bed": "star"},
        plan=[(0, "day", "floor", "cowhat", "alien", "hop"), (20, "day", "floor", ("cowhat", "rocket"), "ball_", "hop"), (45, "night", "floor", "rocket", "star", "sway"), (67, "day", "floor", ("rocket", "cowhat"), "racer", "swim"), (86, "bokeh", "floor", "alien", ("cowhat", "rocket"), "hop"),
              (104, "day", "floor", ("cowhat", "rocket"), ("alien", "ball_"), "parade")]),
    "guest": dict(
        seq="Be Our Guest - Beauty and the Beast", media="Be Our Guest - Beauty and the Beast.mp3", secs=224.8, lyrics=["Lumiere", "Mrs Potts", "CHORUS"], end=220, size=31, cols=[(180, 20, 60), (255, 190, 50), (30, 60, 180), (255, 235, 190)], beats="Beat Count",
        cues={"cheese": "cheese", "tea": "teapot", "souffle": "cupcake", "napkin": "ribbon", "presents": "gift", "wine": "candles"},
        plan=[(0, "curtain", "dark", "candles", None, "sway"), (26, "curtain", "dark", "candles", "plate", "hop"), (60, "rays", "floor", "candles", "plate", "parade"), (82, "bokeh", "floor", "plate", ("cupcake", "teapot"), "hop"), (100, "night", "dark", "candles", None, "sway"),
              (126, "curtain", "dark", "teapot", "teapot", "hop"), (151, "stripes", "floor", "teapot", ("plate", "cupcake"), "parade"), (164, "swirl", "floor", "candles", ("candles", "plate"), "hop"), (192, "rays", "waves", "plate", ("teapot", "cupcake", "plate"), "swim"),
              (210, "curtain", "floor", "candles", "rose", "hop")]),
    "caroline": dict(
        seq="Sweet Caroline - Neil Diamond", media="Sweet Caroline.mp3", secs=201.2, lyrics=["Lyrics"], end=196, size=30, cols=[(20, 70, 170), (230, 40, 60), (245, 245, 255), (70, 190, 90)], cues={"spring": "flower", "summer": "sun", "night": "moon", "hands": "hand", "sweet": "heart"},
        plan=[(0, "night", "grass", "baseball", "baseball", "sway"), (15, "day", "grass", "flower", "baseball", "sway"), (40, "bokeh", "dark", "trumpet", "note", "hop"), (52, "rays", "floor", "trumpet", "hand", "hop"), (82, "day", "grass", "baseball", "flower", "sway"),
              (112, "bokeh", "dark", "trumpet", "trumpet", "hop"), (122, "stripes", "floor", "hand", ("hand", "baseball"), "hop"), (153, "night", "grass", "baseball", "heart", "sway"), (169, "rays", "floor", "trumpet", ("hand", "trumpet"), "hop")]),
    "elfsong": dict(
        seq="The Elf Song", media="The Elf Song.mp3", secs=163.9, lyrics=["Lyrics"], end=160, size=33, cols=[(30, 170, 60), (255, 60, 40), (255, 235, 120), (90, 60, 210)], cues={"santa*": "santa", "cookies": "cookie", "shelf": "gift", "toys": "rocket", "sleigh": "sleigh", "reindeer": "reindeer"},
        plan=[(0, "village", "snow", "elf", None, "hop"), (7, "eq", "floor", "elf", "elf", "hop"), (29, "green", "snow", "elf", "gift", "sway"), (36, "stripes", "floor", "elf", "elf", "hop"), (64, "snow", "snow", "elf", ("elf", "cane"), "parade"), (93, "eq", "floor", "guitar", "elf", "hop"),
              (114, "bokeh", "dark", "elf", "bauble", "sway"), (122, "swirl", "floor", "elf", ("elf", "guitar"), "hop")]),
    "herbie": dict(
        seq="Herbie the Elf Joke Pack", media="Herbie the Elf Joke Pack.mp3", secs=87.3, lyrics=["Herbie"], end=84, size=33, cols=[(60, 130, 230), (250, 250, 180), (240, 70, 90), (40, 160, 130)], cues={"reindeer": "reindeer", "rudolph": "reindeer", "santa*": "santa", "tree": "pine", "christmas*": "ribbon"},
        plan=[(0, "curtain", "dark", "elf", "cane", "sway"), (20, "snow", "snow", "elf", "gift", "hop"), (38, "stripes", "dark", "elf", "snowman", "hop"), (55, "village", "snow", "elf", "bauble", "sway"), (70, "bokeh", "floor", "elf", ("elf", "cane"), "hop")]),
    "bluey": dict(
        seq="Bluey - Theme Song Remix", media="Bluey - Theme Song Remix.mp3", secs=127.8, end=123, size=33, cols=[(70, 150, 240), (250, 150, 60), (255, 230, 130), (130, 210, 120)],
        plan=[(0, "day", "grass", "dog", None, "hop"), (8, "eq", "floor", "dog", "dog", "hop"), (28, "day", "grass", "dog", ("balloon", "dog"), "hop"), (36, "swirl", "floor", "dog", "dog", "parade"), (63, "day", "grass", "balloon", ("sunflower", "dog"), "sway"),
              (83, "rays", "waves", "dog", "balloon", "swim"), (90, "eq", "floor", "dog", ("dog", "note"), "hop")]),
    "olaf": dict(
        seq="That Time of Year - Olaf", media="That Time of Year - Olaf.mp3", secs=215.5, lyrics=["Lyrics", "Lyrics 2"], end=212, size=31, cols=[(40, 110, 210), (255, 130, 60), (220, 40, 70), (200, 235, 255)],
        cues={"door*": "house", "candles": "candles", "cookie*": "cookie", "chimney*": "chimney", "presents": "gift", "sleigh": "sleigh", "tree": "pine", "fire": "candles", "bells": "bell", "scarves": "ribbon", "wreath": "ribbon", "stocking*": "gift", "fruitcake": "cupcake"},
        plan=[(0, "snow", "snow", "snowman", "pine", "sway"), (34, "village", "snow", "snowman", "house", "hop"), (62, "green", "snow", "snowman", ("candles", "bell"), "hop"), (80, "stripes", "floor", "snowman", ("snowman", "gift"), "hop"), (108, "village", "snow", "snowman", ("house", "pine"), "sway"),
              (128, "bokeh", "floor", "snowman", ("cookie", "gift"), "parade"), (152, "aurora", "ice", "snowman", "flake", "sway"), (160, "stripes", "floor", "snowman", ("snowman", "bell"), "hop"), (187, "snow", "snow", "snowman", ("snowman", "house"), "parade")]),
    "princesses": dict(
        seq="Best of Disney Princesses", media="Best_of_Disney_Princesses.mp3", secs=685.1, end=680, size=31, cols=[(255, 110, 180), (130, 190, 255), (255, 220, 120), (190, 130, 255)],
        plan=[(0, "curtain", "floor", "castle", "crown", "sway"), (8, "day", "grass", "apple", ("bird", "apple"), "sway"), (38, "night", "floor", "slipper", "star", "sway"), (76, "bokeh", "floor", "castle", ("slipper", "crown"), "hop"), (109, "day", "grass", "rose", ("bird", "blossom"), "sway"),
              (150, "sea", "sand", "shell", ("fish", "shell"), "swim"), (180, "sea", "deep", "seahorse", ("fish", "jelly"), "swim"), (196, "curtain", "floor", "rose", ("teapot", "candles"), "hop"), (222, "night", "clouds", "carpet", "lamp", "sway"), (250, "night", "clouds", "carpet", "star", "swim"),
              (275, "leaffall", "waves", "leaf", ("leaf", "bird"), "swim"), (312, "dawn", "grass", "bird", "leaf", "swim"), (341, "curtain", "dark", "blossom", "lantern", "sway"), (372, "rays", "waves", "dragon", ("lantern", "blossom"), "hop"), (403, "swirl", "deep", "frog", ("frog", "flower"), "hop"),
              (438, "night", "deep", "lantern", "lantern", "sway"), (478, "aurora", "waves", "lantern", ("lantern", "sunflower"), "swim"), (512, "day", "grass", "bow_arrow", "horse", "swim"), (560, "snow", "ice", "icepalace", "flake", "sway"), (594, "aurora", "ice", "flake", ("flake", "crown"), "hop"),
              (628, "day", "waves", "boat", ("boat", "palm"), "swim"), (655, "dawn", "waves", "palm", "boat", "swim")]),
    "aladdin": dict(
        seq="A Whole New World - Aladdin", media="Aladdin - A Whole New World.mp3", secs=160.5, lyrics=["Aladdin", "Jasmine"], end=157, size=30, cols=[(90, 30, 170), (255, 180, 60), (30, 110, 200), (230, 70, 140)], cues={"star": "star", "heart": "heart", "diamond": "star", "moon": "moon"},
        plan=[(0, "night", "clouds", "lamp", None, "sway"), (14, "night", "clouds", "carpet", "star", "sway"), (42, "aurora", "clouds", "carpet", "lamp", "sway"), (64, "night", "waves", "moon", "carpet", "swim"), (84, "day", "clouds", "carpet", "bird", "swim"),
              (102, "bokeh", "clouds", "carpet", ("star", "lamp"), "sway"), (121, "aurora", "clouds", "carpet", "carpet", "swim"), (144, "night", "clouds", "moon", "star", "sway")]),
    "springsteen": dict(
        seq="Santa Claus Is Comin to Town - Bruce Springsteen", media="Santa Claus Is Comin to Town - Bruce Springsteen.mp3", secs=267.7, lyrics=["Lyric1", "Lyric2"], end=264, size=31, cols=[(190, 20, 30), (40, 80, 200), (255, 210, 130), (240, 240, 250)],
        cues={"list": "gift", "sleeping": "moon", "guitar*": "guitar", "saxophone*": "sax"},
        plan=[(0, "village", "snow", "bell", "pine", "sway"), (28, "night", "snow", "guitar", "bell", "sway"), (51, "snow", "snow", "santa", "gift", "hop"), (72, "stripes", "floor", "santa", ("guitar", "drum"), "hop"), (96, "village", "snow", "santa", "house", "hop"),
              (114, "eq", "floor", "guitar", "santa", "hop"), (135, "rays", "floor", "sax", ("sax", "note"), "hop"), (166, "green", "keys", "santa", None, "hop"), (190, "night", "snow", "santa", "bauble", "sway"), (207, "bokeh", "floor", "sax", ("drum", "guitar"), "hop"),
              (222, "stripes", "floor", "santa", ("santa", "sax", "guitar"), "hop"), (250, "village", "snow", "santa", "gift", "parade")]),
    "santashark": dict(
        seq="Santa Shark", media="Santa Shark.mp3", secs=157.1, lyrics=["Lyrics"], end=152, size=32, cols=[(230, 30, 50), (0, 170, 200), (255, 240, 200), (30, 200, 120)], cues={"elf": "elf", "toys": "gift", "christmas*": "pine", "sleigh": "sleigh", "reindeer": "reindeer"},
        plan=[(0, "sea", "deep", "santashark", None, "hop"), (15, "sea", "deep", "santashark", "santashark", "swim"), (41, "stripes", "waves", "santashark", "fish", "swim"), (54, "snow", "ice", "santashark", ("santashark", "gift"), "hop"), (72, "sea", "sand", "santashark", ("crab", "santashark"), "hop"),
              (90, "eq", "floor", "santashark", "santashark", "hop"), (112, "swirl", "waves", "santashark", "santashark", "swim"), (132, "stripes", "floor", "santashark", ("santashark", "bauble"), "hop")]),
    "twelve": dict(
        seq="12 Days of Christmas - Relient-K", media="Relient-K-12-Days-of-Christmas-Edit.mp3", secs=205.9, lyrics=["Main Lyrics"], end=204, size=31, cols=[(170, 20, 50), (30, 130, 70), (255, 205, 90), (90, 150, 240)],
        cues={"partridge": "peartree", "doves": "bird", "hens": "hen", "birds": "bird", "rings": "rings", "geese": "egg", "swans": "swan", "maids": "milk", "ladies": "dancer", "lords": "lordhat", "pipers": "pipe", "drummers": "drum"},
        plan=[(0, "village", "snow", "gift", "pine", "sway"), (14, "snow", "snow", "peartree", "gift", "hop"), (43, "green", "snow", "gift", "hen", "hop"), (56, "stripes", "floor", "gift", "bauble", "hop"), (80, "snow", "ice", "gift", "swan", "swim"), (113, "bokeh", "floor", "gift", ("dancer", "lordhat"), "hop"),
              (143, "village", "snow", "guitar", ("milk", "egg"), "hop"), (164, "eq", "floor", "gift", ("drum", "pipe"), "hop"), (185, "swirl", "floor", "peartree", ("bird", "hen", "swan", "drum"), "parade")]),
    "free": dict(
        seq="Free - KPop - Rumi and Jinu", media="Rumi & Jinu - Free.m4a", secs=187.7, lyrics=["Rumi", "Jinu"], end=185, size=30, cols=[(150, 60, 240), (255, 90, 190), (70, 220, 230), (255, 200, 110)], cues={"dark": "moon", "hand": "hand", "smile": "heart", "sun*": "sun"},
        plan=[(0, "night", "deep", "moon", "lantern", "sway"), (28, "aurora", "deep", "lantern", "butterfly", "sway"), (45, "swirl", "floor", "butterfly", "lantern", "hop"), (72, "eq", "floor", "mic", "star", "hop"), (86, "night", "waves", "lantern", "lantern", "swim"), (100, "aurora", "floor", "butterfly", ("heart", "butterfly"), "hop"),
              (130, "swirl", "waves", "mic", ("lantern", "star"), "swim"), (154, "rays", "floor", "butterfly", "butterfly", "hop"), (168, "night", "deep", "moon", "lantern", "sway")]),
    "gummi": dict(
        seq="Gummibar - Ring The Bells (2026)", media="Gummibar - Ring The Bells (2026).mp3", secs=166, lyrics=["Lyrics"], end=162, size=33, cols=[(100, 230, 50), (255, 50, 90), (255, 215, 50), (50, 120, 255)], cues={"star": "star", "tree": "pine", "snowy": "flake", "hands": "hand", "nose": "reindeer", "lights": "light"},
        plan=[(0, "snow", "snow", "bell", "bell", "hop"), (11, "eq", "floor", "gummy", "gummy", "hop"), (18, "swirl", "floor", "gummy", "bell", "hop"), (44, "village", "snow", "gummy", ("gummy", "pine"), "parade"), (70, "bokeh", "dark", "gummy", "light", "sway"), (78, "stripes", "floor", "gummy", "gummy", "hop"),
              (104, "aurora", "ice", "bell", "gummy", "swim"), (111, "eq", "floor", "gummy", ("gummy", "bell"), "hop"), (128, "rays", "waves", "gummy", "gummy", "parade"), (151, "green", "snow", "bell", ("gummy", "gift"), "hop")]),
    "knewit": dict(
        seq="", audio="",                                            # files: projection_local.json
        media="I Knew It I Knew You.mp3", secs=178, lyrics=["Taylor Swift"], end=175, size=31, cols=[(220, 70, 50), (255, 200, 90), (80, 160, 220), (170, 110, 60)],
        cues={"love": "heart", "friend": "heart", "light": "star", "window": "house", "summer": "sunflower", "smile": "sun"},
        plan=[(0, "dawn", "grass", "cowhat", "sunflower", "sway"), (15.9, "day", "grass", "horse", "sunflower", "sway"), (36.5, "bokeh", "floor", "cowhat", "star", "hop"), (62.4, "dawn", "grass", "horse", "cowhat", "swim"), (83, "night", "grass", "guitar", "star", "sway"),
              (108.8, "day", "floor", "cowhat", ("horse", "ball_"), "hop"), (134.6, "rays", "floor", "guitar", ("star", "cowhat"), "hop"), (150.1, "dawn", "grass", "horse", ("sunflower", "heart"), "parade")]),
    "takehome": dict(
        seq="", audio="", words="",                                  # files: projection_local.json
        media="Take Me Home 4 Christmas.mp3", secs=177.8, end=175, size=31, cols=[(210, 40, 50), (40, 120, 90), (255, 220, 150), (60, 100, 200)],
        cues={"love": "heart", "snow": "flake", "tree": "pine", "lights": "light", "star": "star", "santa*": "santa", "bells": "bell", "home": "house", "gift*": "gift", "stocking*": "gift"},
        plan=[(0, "village", "snow", "house", "pine", "sway"), (22, "snow", "snow", "racer", "house", "sway"), (44, "green", "snow", "ribbon", "light", "hop"), (66, "village", "snow", "snowman", ("house", "pine"), "hop"), (88, "night", "snow", "house", "star", "sway"),
              (110, "stripes", "floor", "heart", ("gift", "bauble"), "hop"), (132, "snow", "snow", "snowman", "racer", "swim"), (152, "village", "snow", "house", ("pine", "heart"), "hop")]),
    "eotw": dict(
        seq="SIENNA SPIRO - The End Of The World (2026) v12", media="SIENNA SPIRO - The End Of The World (2026).mp3", secs=169.5, lyrics=["Lyrics"], end=168.5, size=30,
        cols=[(20, 50, 220), (255, 205, 140), (150, 200, 255), (170, 20, 60)],
        cues={"sun": "sun", "sea": "seawave", "birds": "bird", "stars": "star", "world": "globe", "love": "heart", "morning": "sun", "heart": "heart", "goodbye": "hand"},
        plan=[(0, "night", "waves", "moon", "star", "sway"), (5.35, "dawn", "waves", "sun", "bird", "swim"), (14.7, "sea", "deep", "boat", "shell", "swim"), (21.7, "aurora", "waves", "globe", ("heart", "star"), "sway"),
              (33.3, "dawn", "clouds", "bird", "bird", "swim"), (42.6, "night", "dark", "star", "star", "sway"), (49.6, "aurora", "clouds", "globe", ("globe", "star"), "hop"), (61.25, "dawn", "grass", "sun", ("flower", "bird"), "sway"),
              (70.6, "bokeh", "floor", "clock", ("clock", "star"), "sway"), (89, "bokeh", "floor", "heart", "heart", "hop"), (98.55, "night", "waves", "candles", "star", "sway"), (105.5, "aurora", "clouds", "globe", ("heart", "star"), "hop"),
              (117.2, "bokeh", "floor", "rose", ("rose", "butterfly"), "sway"), (127.6, "rays", "floor", "rose", ("rose", "heart"), "hop"), (131.2, "aurora", "waves", "globe", ("globe", "heart"), "hop"),
              (140.5, "night", "waves", "moon", "star", "sway"), (149.8, "rays", "clouds", "heart", ("star", "heart"), "hop"), (158.15, "night", "dark", "moon", "star", "sway")]),
}

_local = Path(__file__).with_name("projection_local.json")           # file places of this computer only, not in the repo
for _k, _v in (json.loads(_local.read_text(encoding="utf-8")) if _local.exists() else {}).items():
    SONGS[_k].update(_v)

from projection_plans2 import CHRISTMAS, OTHERS  # noqa: E402
SONGS.update(CHRISTMAS)
SONGS.update(OTHERS)
from projection_plans3 import MORE  # noqa: E402
SONGS.update(MORE)
