import random
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# matplotlib comes with these fonts, so there's no download
FONTS = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
SIZE = 16  # each picture is 16 x 16 pixels

def draw_letter(letter, font_name):
    """Draw one letter, a bit crooked and grainy."""
    font = ImageFont.truetype(FONTS / f"{font_name}.ttf", 40)
    picture = Image.new("L", (64, 64), 0)
    middle = (32 + random.randint(-2, 2),
              32 + random.randint(-2, 2))
    ImageDraw.Draw(picture).text(
        middle, letter, fill=255, font=font, anchor="mm"
    )
    picture = picture.rotate(random.uniform(-8, 8))
    picture = picture.resize((SIZE, SIZE))

    pixels = np.array(picture, dtype=float)
    grain = [random.gauss(0, 25) for _ in range(SIZE * SIZE)]
    pixels += np.array(grain).reshape(SIZE, SIZE)
    return pixels.clip(0, 255).flatten()
