import numpy as np
from PIL import Image

from letters import ALPHABET, X_test, y_test

def make_note(word, seed):
    """A fake phone photo of a word, with a shadow and grain."""
    random = np.random.default_rng(seed)
    wide = 130 * len(word) + 60
    ink = np.zeros((240, wide))
    for spot, letter in enumerate(word):
        choices = (y_test == ALPHABET.index(letter)).nonzero()[0]
        picture = X_test[random.choice(choices), :, :, 0]
        size = int(random.integers(90, 125))
        big = Image.fromarray(picture.astype("uint8")).resize(
            (size, size)).rotate(random.uniform(-12, 12))
        top = random.integers(20, 220 - size)
        left = 30 + 130 * spot
        ink[top:top + size, left:left + size] = np.array(big)
    shadow = np.linspace(225, 120, wide)    # darker on the right
    photo = shadow * (1 - 0.8 * ink / 255)
    photo += random.normal(0, 5, photo.shape)
    return photo.clip(0, 255).astype("uint8")

if __name__ == "__main__":
    Image.fromarray(make_note("TURBO", seed=1)).save("note.png")
    print("Saved note.png")
