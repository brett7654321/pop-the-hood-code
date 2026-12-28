from song_match import most_like, scaled

print("All clues equal:")
print("  ", ", ".join(most_like("Night Shift", scaled)))

quiet = scaled.copy()
quiet["milliseconds"] *= 0.2   # length barely matters
print("Length turned down:")
print("  ", ", ".join(most_like("Night Shift", quiet)))
