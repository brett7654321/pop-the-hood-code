from collections import Counter

import keras
import matplotlib.pyplot as plt

from letters import ALPHABET, X_test, y_test

model = keras.models.load_model("neat.keras")
guesses = model.predict(X_test, verbose=0).argmax(axis=1)
wrong = (guesses != y_test).nonzero()[0]
pairs = Counter("".join(sorted(ALPHABET[y_test[i]]
                               + ALPHABET[guesses[i]]))
                for i in wrong)
print(f"{len(wrong)} mistakes in {len(y_test):,} letters")
for pair, count in pairs.most_common(5):
    print(f"  {pair[0]} and {pair[1]}: {count}")

fig, axes = plt.subplots(1, 10, figsize=(12, 1.8))
for box, i in zip(axes, wrong):
    box.imshow(X_test[i, :, :, 0], cmap="gray_r")
    box.set_title(f"{ALPHABET[y_test[i]]}, not "
                  f"{ALPHABET[guesses[i]]}", fontsize=10)
    box.axis("off")
plt.tight_layout()
plt.savefig("mistakes.png", dpi=200)
plt.show()
