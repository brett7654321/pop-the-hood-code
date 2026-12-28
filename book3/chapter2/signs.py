import random

import numpy as np
from PIL import Image, ImageDraw

SHAPES = ["circle", "triangle", "square", "diamond"]

def draw_sign(shape, left=6, right=26):
    """One 32x32 picture, with a sign somewhere in it."""
    picture = Image.new("L", (32, 32), random.randint(20, 110))
    pen = ImageDraw.Draw(picture)
    x, y = random.randint(left, right), random.randint(6, 26)
    size, ink = random.randint(4, 6), random.randint(150, 250)
    if shape == "circle":
        pen.ellipse((x - size, y - size, x + size, y + size),
                    fill=ink)
    else:
        sides = 3 if shape == "triangle" else 4
        turn = 45 if shape == "diamond" else 0
        pen.regular_polygon((x, y, size), sides, turn, fill=ink)
    noise = np.random.normal(0, 15, (32, 32))
    return np.clip(np.array(picture) + noise, 0, 255)

def make_signs(count, seed, left=6, right=26):
    random.seed(seed)
    np.random.seed(seed)
    answers = np.array([i % 4 for i in range(count)])
    pictures = [draw_sign(SHAPES[a], left, right)
                for a in answers]
    # Keras wants a last number for the colors: 1 = gray
    return np.array(pictures).reshape(-1, 32, 32, 1), answers
