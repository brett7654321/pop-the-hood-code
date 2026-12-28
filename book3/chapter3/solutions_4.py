import numpy as np

from letters import ALPHABET
from many_notes import WORDS, look_at_notes, spell

def best_word(chances):
    """Which word on the list fits all the letters best?"""
    def fit(word):
        if len(word) != len(chances):
            return -np.inf
        return sum(np.log(chances[spot][ALPHABET.index(letter)]
                          + 1e-9)
                   for spot, letter in enumerate(word))
    return max(WORDS, key=fit)

results = look_at_notes()
alone = sum(spell(c) == word for word, c in results)
helped = sum(best_word(c) == word for word, c in results)
print(f"Letter by letter: {alone} of {len(results)}")
print(f"With a word list: {helped} of {len(results)}")
for word, chances in results:
    if spell(chances) != word == best_word(chances):
        print(f"Read {spell(chances)}, fixed it to {word}")
        break
