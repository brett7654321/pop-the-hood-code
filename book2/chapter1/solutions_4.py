from song_match import scaled

def distance(a, b):
    gaps = scaled.loc[a] - scaled.loc[b]
    return (gaps ** 2).sum() ** 0.5

now = "Slow Sunday"
waiting = [title for title in scaled.index if title != now]
print(f" 1. {now}")
for spot in range(2, len(scaled) + 1):
    following = min(waiting, key=lambda t: distance(now, t))
    print(f"{spot:2}. {following:17}"
          f" (jump {distance(now, following):.1f})")
    waiting.remove(following)
    now = following
