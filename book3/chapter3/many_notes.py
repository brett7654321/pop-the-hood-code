import keras
import numpy as np

from clean_up import find_letters
from letters import ALPHABET
from make_note import make_note

WORDS = ["TURBO", "BRAKE", "TRUCK", "DRIFT", "SPEED", "WHEEL",
         "TRACK", "MOTOR", "CHASE", "GEARS"]

def look_at_notes(count=200):
    """Make some notes, and return each word with its chances."""
    model = keras.models.load_model("reader.keras")
    results = []
    for seed in range(count):
        word = WORDS[seed % len(WORDS)]
        letters = find_letters(make_note(word, seed))
        results.append((word, model(letters).numpy()))
    return results

def spell(chances):
    return "".join(ALPHABET[i] for i in chances.argmax(axis=1))

if __name__ == "__main__":
    results = look_at_notes()
    split = [(w, c) for w, c in results if len(c) == len(w)]
    right = sum(a == b for word, chances in split
                for a, b in zip(word, spell(chances)))
    print(f"Split correctly:  {len(split)} of {len(results)}")
    print(f"Letters right:    {right / (5 * len(split)):.1%}")
    perfect = sum(spell(c) == w for w, c in results)
    print(f"Whole words right: {perfect} of {len(results)}")
