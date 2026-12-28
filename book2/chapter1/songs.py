import pandas as pd

# title: (milliseconds, bpm, energy 1-10, singing 0-10)
SONGS = {
    "Redline":           (201437, 172, 9, 6),
    "Burnout Season":    (238806, 168, 9, 7),
    "Quarter Mile":      (187919, 160, 8, 2),
    "Nitrous Heart":     (262694, 174, 10, 5),
    "Night Shift":       (224288, 122, 6, 1),
    "Neon Overpass":     (305285, 118, 6, 0),
    "Midnight Garage":   (243991, 126, 7, 2),
    "Slow Sunday":       (199363, 74, 2, 8),
    "Porch Light":       (236732, 80, 2, 9),
    "Rain on the Hood":  (268916, 70, 1, 3),
    "Long Way Home":     (222214, 92, 4, 9),
    "County Road":       (190030, 98, 5, 8),
}
songs = pd.DataFrame.from_dict(
    SONGS, orient="index",
    columns=["milliseconds", "bpm", "energy", "singing"],
)
