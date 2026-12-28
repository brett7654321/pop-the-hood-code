import numpy as np
from PIL import Image

def find_letters(photo):
    """Turn a gray photo of one word into neat 28x28 letters."""
    # 1. How much darker than the nearby paper is each pixel?
    paper = np.percentile(photo, 80, axis=0)
    ink = paper - photo.astype(float)
    ink[ink < 0.25 * paper] = 0         # shadows aren't ink

    # 2. Cut wherever there's a gap with no ink
    letters, start = [], None
    busy = (ink > 0).sum(axis=0) > 1
    for column, has_ink in enumerate(list(busy) + [False]):
        if has_ink and start is None:
            start = column
        elif not has_ink and start is not None:
            if column - start > 5:      # skip little specks
                letters.append(neaten(ink[:, start:column]))
            start = None
    return np.array(letters)

def neaten(ink):
    """Trim, shrink, and center one letter."""
    rows = ((ink > 0).sum(axis=1) > 1).nonzero()[0]
    ink = ink[rows[0]:rows[-1] + 1]
    ink = (ink / ink.max() * 255).astype("uint8")
    small = Image.fromarray(ink)
    small.thumbnail((24, 24))           # longest side is 24
    page = Image.new("L", (28, 28))
    page.paste(small, ((28 - small.width) // 2,
                       (28 - small.height) // 2))
    return np.array(page).reshape(28, 28, 1)
