"""Plans for the show's own 2026 sequences that were not on the playlist (user 2026-12-23): see projection_plans.py. Single cue words only."""


def _s(name, secs, end, cols, plan, cues=None, media=None, **kw):
    return dict(seq=name, media=(media or name) + ".mp3", secs=secs, end=end, lyrics=["Lyrics"], cols=cols, plan=plan, cues=cues or {}, **kw)


CHRISTMAS = {
    "decorations": _s("Bob Rivers - Decorations (2026)", 150.0, 146, [(238, 52, 38), (28, 196, 96), (255, 214, 48), (48, 116, 250)], [
        (0, "night", "snow", "light", "light", "sway"), (7, "village", "snow", "house", ("light", "cane"), "hop"), (21, "village", "snow", "santa", ("cane", "reindeer"), "hop"),
        (32, "stripes", "floor", "plug", ("light", "plug"), "hop"), (59, "night", "snow", "house", ("snowman", "light"), "sway"), (77, "eq", "dark", "plug", "light", "hop"),
        (88, "rays", "snow", "angel", "star", "sway"), (94, "green", "snow", "nutcracker", ("nutcracker", "drum"), "parade"), (108, "swirl", "floor", "light", ("cane", "bauble"), "hop"),
        (126, "stripes", "floor", "plug", ("santa", "light", "reindeer"), "parade"), (141, "village", "snow", "house", "light", "sway")],
        {"cars": "racer", "santa": "santa", "candy": "cane", "reindeer": "reindeer", "icicle": "flake", "power": "plug", "plugged": "plug", "fire": "campfire", "knock": "door", "manger": "star",
         "nutcrackers": "nutcracker", "drummer": "drum", "easter": "egg", "amen": "angel"}, size=30),
    "buildsnowman": _s("Do You Wanna Build a Snowman - Kristen Bell (2026)", 201.2, 199, [(120, 205, 245), (238, 130, 190), (170, 225, 150), (110, 120, 225)], [
        (0, "snow", "snow", "castle", "flake", "sway"), (9, "snow", "snow", "door", "snowman", "hop"), (30, "village", "snow", "snowman", ("snowman", "flake"), "hop"), (40, "night", "snow", "castle", "star", "sway"),
        (57, "bokeh", "floor", "door", ("snowman", "bike"), "hop"), (76, "swirl", "ice", "clock", "flake", "swim"), (108, "sea", "waves", "boat", "seawave", "swim"), (122, "night", "snow", "castle", "flake", "sway"),
        (146, "snow", "snow", "door", "flake", "sway"), (180, "night", "snow", "heart", "snowman", "sway")],
        {"snowman": "snowman", "door": "door", "bike": "bike", "ride": "bike", "hang": "crown", "tick": "clock", "heart": "heart"}, size=31),
    "jackson5": _s("Jackson 5 - Santa Claus Is Coming To Town (2026)", 139.15, 137, [(255, 108, 24), (232, 36, 84), (255, 226, 70), (24, 168, 164)], [
        (0, "rays", "snow", "santa", "bell", "hop"), (13, "bands", "floor", "santa", "gift", "hop"), (20, "eq", "floor", "santa", ("mic", "star"), "hop"), (32, "village", "snow", "elf", "stocking", "sway"),
        (39, "bands", "floor", "santa", ("santa", "reindeer"), "parade"), (52, "night", "snow", "moon", "house", "sway"), (64, "stripes", "floor", "elf", "gift", "hop"), (71, "rays", "floor", "sleigh", ("reindeer", "santa"), "parade"),
        (91, "eq", "keys", "santa", ("note", "mic"), "hop"), (102, "green", "snow", "nutcracker", ("trumpet", "drum", "elephant", "boat", "racer"), "parade"), (117, "bands", "floor", "santa", ("elf", "santa", "bell"), "hop")],
        {"list": "stocking", "twice": "number2", "sleeping": "moon", "awake": "clock", "horns": "trumpet", "drums": "drum", "elephants": "elephant", "boats": "boat", "cars": "racer"}, size=31),
    "jonas": _s("Jonas Brothers - Coming Home This Christmas (2026)", 110.3, 108, [(208, 44, 62), (58, 92, 176), (255, 188, 92), (70, 156, 120)], [
        (0, "night", "snow", "house", "pine", "sway"), (7, "night", "dark", "house", "light", "sway"), (23, "bokeh", "snow", "stocking", "bauble", "sway"), (39, "village", "snow", "plane", ("house", "pine"), "hop"),
        (54, "rays", "floor", "guitar", ("gift", "star"), "hop"), (70, "snow", "snow", "racer", ("house", "snowman"), "swim"), (86, "stripes", "floor", "house", ("heart", "bell"), "hop"), (104, "night", "snow", "house", "light", "sway")],
        {"lights": "light", "fire": "campfire", "plane": "plane", "night": "moon", "lonely": "moon", "minute": "clock"}, size=30),
    "mariah": _s("Mariah Carey - All I Want For Christmas Is You (2026)", 242.9, 240, [(236, 24, 48), (255, 176, 205), (255, 232, 180), (206, 60, 120)], [
        (0, "night", "snow", "bell", "flake", "sway"), (18, "bokeh", "snow", "pine", "gift", "sway"), (50, "rays", "floor", "bell", ("bell", "heart"), "hop"), (73, "village", "snow", "stocking", ("stocking", "gift"), "hop"),
        (86, "stripes", "floor", "heart", ("heart", "bauble"), "hop"), (108, "snow", "snow", "mistletoe", ("reindeer", "snowman"), "hop"), (131, "bands", "floor", "heart", ("ribbon", "heart"), "hop"),
        (150, "green", "snow", "light", ("light", "bauble"), "sway"), (166, "aurora", "snow", "sleigh", ("reindeer", "bell"), "parade"), (184, "village", "snow", "door", ("gift", "heart"), "hop"), (201, "swirl", "floor", "heart", ("heart", "bell", "star"), "hop"),
        (229, "night", "snow", "bell", "heart", "sway")],
        {"presents": "gift", "tree": "pine", "stocking": "stocking", "fireplace": "campfire", "santa": "santa", "mistletoe": "mistletoe", "list": "stocking", "pole": "cane", "awake": "clock", "reindeer": "reindeer", "lights": "light",
         "sleigh": "sleigh", "bells": "bell", "door": "door"}, size=31),
    "nsync": _s("NSYNC - Merry Christmas Happy Holidays (2026)", 251.3, 249, [(36, 128, 240), (250, 64, 72), (90, 226, 190), (246, 216, 110)], [
        (0, "snow", "snow", "bell", "star", "sway"), (10, "stripes", "floor", "gift", ("bauble", "gift"), "hop"), (24, "snow", "snow", "pine", "flake", "sway"), (33, "village", "snow", "campfire", "stocking", "sway"),
        (44, "bokeh", "snow", "heart", ("house", "pine"), "sway"), (59, "rays", "floor", "mic", ("star", "bell"), "hop"), (81, "eq", "floor", "ribbon", ("gift", "ribbon"), "hop"), (92, "swirl", "snow", "bell", ("bell", "mic"), "hop"),
        (112, "aurora", "snow", "candles", "candles", "sway"), (128, "bands", "floor", "mic", ("pine", "gift", "star"), "hop"), (149, "stripes", "floor", "santa", ("santa", "reindeer"), "parade"), (166, "night", "snow", "angel", "candles", "sway"),
        (184, "eq", "floor", "gift", ("bauble", "bell"), "hop"), (206, "rays", "snow", "sleigh", ("reindeer", "pine"), "parade"), (226, "swirl", "floor", "mic", ("star", "gift", "heart"), "hop"), (243, "village", "snow", "bell", "star", "sway")],
        {"snow": "flake", "stockings": "stocking", "fireside": "campfire", "santa": "santa", "gifts": "gift", "tree": "pine", "bells": "bell", "schools": "house"}, size=30),
    "ptx12": _s("Pentatonix - 12 Days Of Christmas (2026)", 182.4, 180, [(42, 148, 104), (214, 40, 70), (250, 206, 96), (128, 96, 214)], [
        (0, "village", "snow", "gift", "pine", "sway"), (14, "snow", "snow", "gift", ("hen", "bird"), "hop"), (33, "bokeh", "floor", "gift", "rings", "sway"), (58, "sea", "waves", "gift", "swan", "swim"), (74, "day", "grass", "gift", ("milk", "swan"), "sway"),
        (91, "green", "snow", "gift", "drum", "hop"), (109, "stripes", "floor", "gift", ("pipe", "drum"), "parade"), (128, "curtain", "floor", "gift", "dancer", "hop"), (150, "rays", "floor", "gift", ("lordhat", "dancer", "pipe", "drum"), "parade"),
        (163, "eq", "floor", "peartree", ("bird", "hen", "rings", "swan"), "hop")],
        {"partridge": "peartree", "doves": "bird", "hens": "hen", "birds": "bird", "rings": "rings", "geese": "egg", "swans": "swan", "maids": "milk", "drummers": "drum", "pipers": "pipe", "ladies": "dancer", "lords": "lordhat"}, size=31),
    "nightshift": _s("Random Rob - Silent Night Shift (2026)", 447.0, 443, [(66, 78, 212), (244, 158, 40), (46, 190, 178), (206, 52, 150)], [
        (0, "snow", "snow", "sleigh", ("reindeer", "bell"), "sway"), (11, "green", "snow", "ribbon", "bauble", "hop"), (22, "rays", "snow", "crown", "bell", "sway"), (32, "village", "snow", "candles", "lordhat", "hop"), (40, "aurora", "snow", "star", "candles", "sway"),
        (48, "night", "snow", "moon", "star", "sway"), (58, "aurora", "clouds", "angel", "angel", "sway"), (76, "eq", "floor", "boombox", "bauble", "hop"), (93, "stripes", "floor", "gift", ("rings", "bird", "hen", "peartree"), "parade"),
        (111, "bands", "floor", "boombox", ("mic", "bell"), "hop"), (120, "village", "snow", "chimney", "reindeer", "parade"), (139, "swirl", "floor", "santa", ("santa", "elf"), "hop"), (156, "eq", "floor", "discoball", ("gift", "boombox"), "hop"),
        (174, "night", "sand", "crown", ("crown", "star"), "swim"), (193, "bokeh", "floor", "star", ("crown", "gift"), "hop"), (207, "swirl", "waves", "discoball", "star", "hop"), (226, "night", "snow", "clock", "firework", "sway"), (245, "rays", "floor", "cheers", ("firework", "clock"), "hop"),
        (264, "eq", "floor", "boombox", ("discoball", "bauble"), "hop"), (300, "snow", "snow", "crown", "pine", "sway"), (323, "aurora", "clouds", "angel", ("angel", "bell"), "sway"), (345, "bokeh", "floor", "bell", ("angel", "star"), "hop"),
        (376, "village", "snow", "sleigh", ("horse", "bell"), "parade"), (394, "stripes", "floor", "santa", ("reindeer", "bell"), "parade"), (410, "eq", "floor", "discoball", ("santa", "elf", "boombox"), "hop"), (436, "night", "snow", "moon", "star", "sway")],
        {"king": "crown", "rings": "rings", "birds": "bird", "hens": "hen", "doves": "bird", "partridge": "peartree", "chimney": "chimney", "nicholas": "santa", "star": "star", "feast": "candles", "sleigh": "sleigh", "holly": "ribbon"}, size=30),
    "textme": _s("Straight No Chaser - Text Me Merry Christmas (2026)", 160.5, 158, [(64, 184, 255), (255, 84, 110), (88, 214, 116), (255, 240, 205)], [
        (0, "snow", "snow", "phone", "bubble", "sway"), (18, "stripes", "floor", "phone", ("bubble", "pine"), "hop"), (36, "bokeh", "snow", "heart", "phone", "sway"), (56, "village", "snow", "bubble", ("phone", "gift"), "hop"), (69, "night", "keys", "phone", "bubble", "hop"),
        (83, "green", "snow", "bubble", ("phone", "heart"), "hop"), (100, "swirl", "floor", "phone", ("bird", "bubble"), "hop"), (113, "rays", "floor", "phone", ("mistletoe", "bubble"), "hop"), (134, "eq", "floor", "phone", ("phone", "bell"), "parade"), (150, "snow", "snow", "heart", "phone", "sway")],
        {"phone": "phone", "charge": "plug", "smiley": "bubble", "emoji": "bubble", "love": "heart", "mistletoe": "mistletoe", "tweet": "bird", "kiss": "heart", "december": "pine", "keys": "piano"}, size=30),
    "warpigs": _s("There I Ruined It - Deck the Halls War Pigs (2026)", 67.8, 66.5, [(196, 24, 24), (30, 120, 60), (255, 150, 30), (120, 60, 190)], [
        (0, "rays", "dark", "guitar", "bauble", "sway"), (11, "green", "snow", "ribbon", ("bauble", "candles"), "hop"), (25, "village", "snow", "troll", ("harp", "bell"), "hop"), (32, "eq", "floor", "guitar", ("guitar", "drum"), "hop"),
        (43, "night", "dark", "campfire", "campfire", "sway"), (49, "snow", "ice", "snowman", "flake", "hop"), (55, "swirl", "floor", "guitar", ("angel", "drum"), "hop"), (63, "rays", "dark", "guitar", "guitar", "sway")],
        {"holly": "ribbon", "troll": "troll", "carol": "mic", "chestnuts": "campfire", "fire": "campfire", "frost": "flake", "choir": "angel"}, size=31),
}

OTHERS = {
    "igottafeeling": _s("Black Eyed Peas - I Gotta Feeling (2026)", 243.3, 241, [(0, 214, 255), (255, 48, 168), (188, 255, 60), (124, 62, 255)], [
        (0, "night", "deep", "moon", "star", "sway"), (14, "bokeh", "dark", "star", "discoball", "sway"), (32, "eq", "floor", "discoball", ("boombox", "star"), "hop"), (47, "bands", "floor", "boombox", ("mic", "balloonsign"), "hop"), (61, "swirl", "waves", "cheers", ("ball_", "boombox"), "hop"),
        (75, "rays", "floor", "cheers", ("firework", "cheers"), "hop"), (90, "eq", "floor", "firework", ("discoball", "hand"), "hop"), (108, "night", "deep", "star", "firework", "sway"), (120, "aurora", "waves", "discoball", "star", "swim"), (135, "swirl", "floor", "boombox", ("mic", "balloonsign"), "hop"),
        (148, "bands", "floor", "cheers", ("hand", "boombox"), "hop"), (166, "warp", "floor", "discoball", ("discoball", "firework"), "hop"), (180, "eq", "floor", "boombox", ("hand", "mic"), "hop"), (195, "rays", "waves", "clock", ("clock", "balloonsign"), "parade"), (211, "stripes", "floor", "discoball", ("firework", "star"), "hop"),
        (227, "eq", "floor", "firework", ("cheers", "discoball", "boombox"), "hop")],
        {"money": "number_dollar", "ball": "ball_", "roof": "house", "town": "castle", "clock": "clock", "body": "discoball"}, size=31),
    "babylon": _s("Boney M - Rivers of Babylon (2026)", 219.0, 216, [(255, 142, 40), (0, 158, 176), (238, 74, 104), (252, 220, 122)], [
        (0, "dawn", "waves", "palm", "palm", "sway"), (20, "day", "waves", "palm", "boat", "swim"), (37, "sea", "waves", "boat", ("fish", "boat"), "swim"), (54, "night", "sand", "castle", "palm", "sway"), (62, "dawn", "waves", "harp", ("harp", "note"), "sway"), (89, "bands", "floor", "discoball", "dancer", "hop"),
        (110, "aurora", "clouds", "heart", ("bird", "heart"), "swim"), (130, "night", "waves", "lantern", "lantern", "swim"), (142, "day", "waves", "palm", ("boat", "swan"), "swim"), (158, "rays", "floor", "mic", ("harp", "drum"), "hop"), (175, "bands", "floor", "discoball", ("dancer", "mic"), "hop"),
        (192, "dawn", "waves", "sun", ("palm", "boat"), "swim"), (208, "night", "waves", "moon", "lantern", "swim")],
        {"zion": "star", "song": "harp", "heart": "heart", "hearts": "heart", "power": "sun", "dark": "moon"}, size=31),
    "runaway": _s("Carly Rae Jepsen - Run Away With Me (2026)", 211.5, 209, [(255, 72, 142), (70, 96, 255), (255, 186, 74), (96, 232, 222)], [
        (0, "night", "deep", "moon", "star", "sway"), (30, "aurora", "waves", "sax", "note", "sway"), (50, "bokeh", "floor", "heart", "racer", "swim"), (73, "night", "waves", "house", ("racer", "moon"), "swim"), (96, "eq", "floor", "sax", ("heart", "star"), "hop"), (111, "rays", "floor", "heart", ("sax", "racer"), "hop"),
        (130, "aurora", "clouds", "balloon", ("balloon", "bird"), "swim"), (144, "night", "deep", "moon", "lantern", "sway"), (165, "swirl", "waves", "racer", ("racer", "heart"), "swim"), (177, "bands", "floor", "sax", ("heart", "discoball"), "hop"), (194, "warp", "floor", "heart", ("star", "racer"), "hop"), (207, "night", "deep", "moon", "star", "sway")],
        {"lips": "heart", "streetlights": "lantern", "party": "discoball", "clouds": "plane", "kite": "butterfly", "secret": "bubble"}, size=30),
    "chicken": _s("Chicken Techno (2026)", 58.8, 57.5, [(255, 222, 0), (255, 60, 40), (40, 232, 120), (230, 60, 255)], [
        (0, "dawn", "grass", "egg", "egg", "hop"), (3, "day", "grass", "chicken", "egg", "hop"), (9, "eq", "floor", "chicken", "chicken", "hop"), (20, "swirl", "dark", "egg", "chicken", "sway"), (22, "stripes", "floor", "chicken", ("chicken", "boombox"), "hop"),
        (34, "warp", "floor", "discoball", "chicken", "parade"), (47, "swirl", "dark", "egg", "egg", "hop"), (49, "eq", "floor", "chicken", ("chicken", "discoball", "egg"), "hop")], size=33),
    "myhouse": _s("Flo Rida - My House (2026)", 190.5, 188.5, [(255, 160, 0), (96, 48, 216), (0, 206, 150), (255, 78, 98)], [
        (0, "night", "dark", "house", "star", "sway"), (11, "bokeh", "floor", "door", ("house", "cheers"), "hop"), (30, "swirl", "floor", "house", "balloonsign", "sway"), (41, "eq", "floor", "house", ("boombox", "house"), "hop"), (64, "rays", "floor", "discoball", ("cheers", "balloonsign"), "hop"), (72, "dawn", "grass", "sun", "house", "sway"),
        (90, "bokeh", "dark", "door", "boombox", "hop"), (101, "bands", "floor", "house", ("discoball", "mic"), "hop"), (125, "eq", "floor", "boombox", ("house", "firework"), "hop"), (133, "stripes", "floor", "ball_", ("ball_", "cheers"), "hop"), (152, "swirl", "floor", "house", ("balloonsign", "door"), "sway"),
        (163, "warp", "floor", "house", ("house", "boombox", "discoball"), "hop"), (176, "rays", "floor", "discoball", ("firework", "house"), "hop")],
        {"champagne": "cheers", "knock": "door", "door": "door", "music": "boombox", "morning": "sun", "touchdown": "ball_", "slam": "ball_", "cash": "number_dollar"}, size=31),
    "baby": _s("Justin Bieber - Baby (2026)", 208.8, 206, [(150, 60, 255), (255, 118, 184), (64, 222, 255), (255, 236, 96)], [
        (0, "bokeh", "floor", "heart", "note", "sway"), (15, "aurora", "waves", "heart", "star", "sway"), (29, "swirl", "floor", "guitar", "heart", "hop"), (45, "eq", "floor", "heart", ("mic", "heart"), "hop"), (60, "rays", "floor", "mic", ("heart", "star"), "hop"), (74, "bokeh", "dark", "heart", ("rings", "gem"), "sway"),
        (88, "night", "waves", "moon", "heart", "swim"), (104, "bands", "floor", "heart", ("discoball", "heart"), "hop"), (134, "stripes", "floor", "ball_", ("boombox", "hand"), "hop"), (150, "day", "grass", "house", ("ball_", "balloonsign"), "hop"), (164, "eq", "floor", "heart", ("mic", "heart", "star"), "hop"),
        (178, "warp", "floor", "guitar", ("heart", "note"), "hop"), (196, "night", "deep", "heart", "star", "sway")],
        {"ring": "gem", "diamond": "gem", "dream": "moon", "starbucks": "cupcake", "playground": "ball_", "school": "house", "broke": "heart"}, size=30),
    "megamix": _s("Justin Bieber - Megamix (2026)", 261.0, 259, [(24, 226, 168), (255, 96, 48), (110, 110, 255), (255, 196, 226)], [
        (0, "warp", "floor", "clock", "heart", "hop"), (14, "eq", "floor", "boombox", ("mic", "star"), "hop"), (41, "swirl", "waves", "door", "butterfly", "swim"), (62, "aurora", "deep", "star", "lantern", "sway"), (76, "rays", "floor", "discoball", ("hand", "star"), "hop"), (92, "sea", "waves", "sun", ("palm", "heart"), "swim"),
        (109, "bands", "floor", "gem", ("gem", "boombox"), "hop"), (133, "bokeh", "floor", "cheers", ("balloonsign", "cheers"), "hop"), (152, "stripes", "floor", "heart", ("note", "dancer"), "hop"), (177, "night", "dark", "campfire", "campfire", "sway"), (196, "eq", "floor", "mic", ("firework", "hand"), "hop"),
        (220, "warp", "waves", "firework", ("star", "discoball"), "hop"), (243, "swirl", "floor", "heart", ("heart", "mic"), "hop")],
        {"door": "door", "world": "globe", "party": "discoball", "fire": "campfire", "music": "boombox", "money": "number_dollar", "billion": "number_dollar"}, size=30),
    "fireball": _s("Pitbull - Fireball (2026)", 241.9, 239, [(255, 74, 0), (255, 204, 20), (214, 0, 76), (0, 170, 220)], [
        (0, "rays", "dark", "fireball", "fireball", "sway"), (6, "bands", "floor", "house", ("fireball", "cheers"), "hop"), (23, "swirl", "floor", "fireball", "drum", "hop"), (31, "eq", "floor", "fireball", ("fireball", "trumpet"), "hop"), (47, "bokeh", "floor", "mic", ("campfire", "trumpet"), "hop"), (62, "rays", "dark", "campfire", "fireball", "hop"),
        (72, "warp", "floor", "fireball", "fireball", "parade"), (89, "eq", "floor", "trumpet", ("fireball", "discoball"), "hop"), (109, "stripes", "floor", "mic", ("drum", "fireball"), "hop"), (124, "night", "dark", "campfire", "fireball", "sway"), (138, "swirl", "floor", "fireball", ("trumpet", "sax"), "hop"), (154, "bands", "floor", "fireball", ("fireball", "guitar"), "hop"),
        (172, "aurora", "waves", "fireball", "drum", "sway"), (187, "bokeh", "dark", "campfire", "fireball", "sway"), (199, "rays", "floor", "fireball", ("firework", "fireball"), "hop"), (218, "eq", "floor", "fireball", ("trumpet", "fireball", "drum"), "parade"), (234, "rays", "dark", "fireball", "fireball", "sway")],
        {"roof": "house", "drinks": "cheers", "worldwide": "globe", "kitty": "lion", "sticks": "campfire"}, media="Pitbull - Fireball (2026) clean-silent-end", size=32),
    "roundandround": _s("Sia - Round and Round (2026)", 146.3, 143, [(255, 90, 70), (110, 226, 140), (120, 150, 255), (255, 214, 150)], [
        (0, "snow", "snow", "wheel", "flake", "sway"), (3, "village", "snow", "wheel", ("pine", "gift"), "hop"), (18, "bokeh", "snow", "heart", ("bell", "heart"), "sway"), (35, "night", "snow", "moon", "light", "sway"), (51, "swirl", "ice", "wheel", ("snowman", "note"), "swim"), (67, "stripes", "floor", "wheel", ("bauble", "reindeer"), "parade"),
        (83, "green", "snow", "bell", ("heart", "ribbon"), "hop"), (99, "aurora", "snow", "moon", ("light", "flake"), "sway"), (116, "swirl", "floor", "wheel", ("snowman", "santa", "pine"), "parade"), (131, "rays", "snow", "wheel", ("star", "heart"), "hop")],
        {"wheel": "wheel", "moon": "moon", "lights": "light", "snow": "flake", "hearts": "heart", "song": "note"}, size=30),
    "opalite": _s("Taylor Swift - Opalite (2026)", 239.0, 236, [(126, 228, 214), (255, 158, 204), (168, 148, 255), (255, 206, 128)], [
        (0, "aurora", "ice", "gem", "star", "sway"), (6, "night", "deep", "house", "lantern", "sway"), (35, "bokeh", "floor", "bird", "note", "sway"), (52, "warp", "waves", "gem", ("gem", "star"), "hop"), (66, "aurora", "clouds", "gem", "gem", "swim"), (87, "night", "dark", "lovephone", "lovephone", "sway"), (104, "bokeh", "dark", "plate", "rose", "sway"), (119, "dawn", "clouds", "bird", "note", "sway"),
        (133, "swirl", "floor", "gem", ("dancer", "gem"), "hop"), (147, "rays", "clouds", "gem", ("gem", "sun"), "swim"), (165, "sea", "waves", "teapot", ("teapot", "boat"), "swim"), (179, "bands", "floor", "gem", ("drum", "gem"), "hop"), (200, "aurora", "floor", "gem", ("dancer", "star"), "hop"), (214, "day", "clouds", "gem", ("butterfly", "gem"), "swim"), (229, "aurora", "ice", "gem", "star", "sway")],
        {"ghosts": "moon", "lightning": "firework", "sunshine": "sun", "phone": "lovephone", "teacup": "teapot", "drum": "drum", "home": "house"}, media="Taylor Swift - Opalite (Video)", size=30),
    "ordinary": _s("Alex Warren - Ordinary (2026)", 183.6, 181, [(236, 186, 96), (72, 120, 206), (246, 232, 214), (152, 84, 132)], [
        (0, "dawn", "waves", "bird", "lantern", "sway"), (8, "dawn", "waves", "sun", ("bird", "lantern"), "swim"), (26, "bokeh", "deep", "lantern", "rose", "sway"), (35, "rays", "clouds", "angel", ("angel", "heart"), "sway"), (48, "aurora", "clouds", "angel", "bird", "swim"), (69, "night", "clouds", "door", ("star", "lantern"), "sway"), (88, "leaffall", "waves", "rose", "lantern", "sway"),
        (95, "rays", "clouds", "angel", ("heart", "angel"), "hop"), (110, "aurora", "clouds", "crown", ("angel", "star"), "swim"), (129, "night", "deep", "heart", "lantern", "sway"), (145, "dawn", "clouds", "bird", "lantern", "sway"), (150, "rays", "floor", "angel", ("angel", "crown", "heart"), "hop"), (166, "aurora", "clouds", "angel", ("angel", "star"), "swim")],
        {"holy": "star", "love": "heart", "vine": "rose", "gate": "door", "world": "globe", "light": "sun", "clouds": "angel"}, size=30),
}
