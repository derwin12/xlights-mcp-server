"""Plans for the painted projector videos: which scene of painted_cast.py plays when. One entry per song:

seq     the sequence's name without .xsq (its Beats and Lyrics tracks are read)     media   the song's file name: the video must have the same name
secs    length      end     when the last fade is over      colours   sky (top, mid, low), line and its softer second colour
plan    (start, scene, {settings of that scene}) in order; shutters: the colours they take turns with
"""
import painted_cast as C

SONGS = {
    "eotw": dict(
        seq="SIENNA SPIRO - The End Of The World (2026) v11", media="SIENNA SPIRO - The End Of The World (2026).mp3", secs=169.5, end=168.5,
        colours=C.CHAMPAGNE, shutters=[(255, 190, 110), (120, 170, 255)],
        plan=[(0, "moonsea", {}), (8.2, "sunrise", {}), (15.4, "tide", {}), (21.7, "earth", {}), (33.3, "birds", {}), (43.0, "stars", {}), (50.2, "earth", {}),
              (62.6, "morning", {}), (75.6, "hourglass", {"secs": 13}), (89.6, "heart", {}), (98.55, "tears", {}), (105.5, "earth", {}), (113.6, "goodbye", {"secs": 4.4}),
              (118.0, "roses", {}), (131.2, "earth", {}), (142.6, "goodbye", {"secs": 6.8}), (149.4, "heart", {}), (158.15, "moonsea", {})]),
}
