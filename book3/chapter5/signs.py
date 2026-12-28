import random
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from street import get_photo

SPEEDS = ["15", "25", "35", "55", "no sign"]
SIZE = 48
STREETS = ["308467964f386972", "3b17ab5107bef9bb",
           "6a23839d173029a4", "e9a622da36f44229",
           "bdd6fd042dec9f9f"]

def draw_sign(speed):
    """Draw one speed limit sign, 80 wide and 100 tall."""
    ink = random.randint(0, 60)
    sign = Image.new("L", (80, 100), random.randint(190, 255))
    pen = ImageDraw.Draw(sign)
    pen.rounded_rectangle((3, 3, 76, 96), 6, outline=ink,
                          width=2)
    for text, y, size in [("SPEED", 20, 20), ("LIMIT", 38, 20),
                          (speed, 70, 50)]:
        font = ImageFont.load_default(size)
        pen.text((40, y), text, ink, font, anchor="mm")
    return sign

def make_picture(answer, streets):
    """A piece of a real street, maybe with a sign pasted on."""
    street = random.choice(streets)
    w = random.randint(40, 250)
    x = random.randint(0, street.shape[1] - w)
    y = random.randint(0, street.shape[0] - w)
    piece = cv2.resize(street[y:y + w, x:x + w], (SIZE, SIZE))
    picture = Image.fromarray(piece)
    if SPEEDS[answer] != "no sign":
        tall = random.randint(36, 48)
        wide = tall * 4 // 5
        sign = draw_sign(SPEEDS[answer]).resize((wide, tall))
        picture.paste(sign, (random.randint(0, SIZE - wide),
                             random.randint(0, SIZE - tall)))
    light = random.uniform(0.5, 1.1)       # shade or sun
    noise = np.random.normal(0, 6, (SIZE, SIZE))
    return np.clip(np.array(picture) * light + noise, 0, 255)

def make_signs(count, seed):
    random.seed(seed)
    np.random.seed(seed)
    streets = [cv2.cvtColor(get_photo(s), cv2.COLOR_BGR2GRAY)
               for s in STREETS]
    answers = np.arange(count) % len(SPEEDS)
    pictures = [make_picture(a, streets) for a in answers]
    return np.array(pictures)[..., None], answers
