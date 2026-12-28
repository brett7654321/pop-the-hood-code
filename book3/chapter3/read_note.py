import sys

import keras
import numpy as np
from PIL import Image

from clean_up import find_letters

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
name = sys.argv[1] if len(sys.argv) > 1 else "note.png"
photo = np.array(Image.open(name).convert("L"))
letters = find_letters(photo)

model = keras.models.load_model("reader.keras")
chances = model.predict(letters, verbose=0)
for row in chances:
    print(f"{ALPHABET[row.argmax()]}  {row.max():.0%} sure")
print("It says:", "".join(ALPHABET[row.argmax()]
                          for row in chances))
