import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

COLORS = ["green", "yellow", "red"]
LIMITS = [25, 35, 55]
GLOW = {"green": (40, 220, 120), "yellow": (250, 200, 40),
        "red": (240, 50, 40)}
INK = (20, 20, 20)

def draw_view(color, limit, meters, fog=0):
    """What the driver sees: a light, and the next sign."""
    sky = [random.randint(60, 230) for _ in range(3)]
    view = Image.new("RGB", (128, 96), tuple(sky))
    pen = ImageDraw.Draw(view)
    for _ in range(4):                     # buildings
        x, y = random.randint(-10, 120), random.randint(15, 50)
        paint = [random.randint(50, 200) for _ in range(3)]
        pen.rectangle((x, y, x + 25, 60), fill=tuple(paint))
    pen.rectangle((0, 60, 128, 96), fill=(90, 90, 90))   # road

    size = 1.3 - meters / 120              # closer = bigger
    x, y = random.randint(15, 45), random.randint(4, 12)
    r = 5 * size
    pen.rectangle((x - 2 * r, y, x + 2 * r, y + 8 * r), fill=INK)
    for i, name in enumerate(["red", "yellow", "green"]):
        cy = y + r * (1.5 + 2.5 * i)
        pen.ellipse((x - r, cy - r, x + r, cy + r),
                    fill=GLOW[name] if name == color
                    else (60, 50, 50))

    x, y = random.randint(85, 105), random.randint(25, 40)
    pen.rectangle((x - 17 * size, y - 21 * size,
                   x + 17 * size, y + 21 * size),
                  fill=(235, 235, 235), outline=INK)
    for text, down, tall in [("LIMIT", -13, 9),
                             (str(limit), 4, 25)]:
        font = ImageFont.load_default(max(5, tall * size))
        pen.text((x, y + down * size), text, INK, font,
                 anchor="mm")

    light = random.uniform(0.35, 1.1)      # dusk to noon
    grain = np.random.normal(0, 12, (96, 128, 3))
    view = np.array(view) * (1 - fog) + 200 * fog
    view = view * light + grain
    return np.clip(view, 0, 255).astype("uint8")

def make_views(count, seed, fog=0):
    """Practice views. Fog goes from 0 up to the given amount."""
    random.seed(seed)
    np.random.seed(seed)
    color = np.random.randint(0, 3, count)
    limit = np.random.randint(0, 3, count)
    meters = np.random.uniform(2, 120, count)
    views = [draw_view(COLORS[c], LIMITS[s], m,
                       random.uniform(0, fog))
             for c, s, m in zip(color, limit, meters)]
    return np.array(views), color, limit, meters
