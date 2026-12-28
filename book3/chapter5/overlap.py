def overlap(a, b):
    """Shared area divided by the area they cover together."""
    ax, ay, aw, ah = a          # left, top, width, height
    bx, by, bw, bh = b
    wide = min(ax + aw, bx + bw) - max(ax, bx)
    tall = min(ay + ah, by + bh) - max(ay, by)
    shared = max(0, wide) * max(0, tall)
    return shared / (aw * ah + bw * bh - shared)

if __name__ == "__main__":
    car = (100, 100, 200, 100)
    guesses = {"Same box": (100, 100, 200, 100),
               "A bit off": (120, 110, 200, 100),
               "Half off": (200, 100, 200, 100),
               "Missed it": (400, 100, 200, 100)}
    for name, box in guesses.items():
        print(f"{name:10} {overlap(car, box):.0%}")
