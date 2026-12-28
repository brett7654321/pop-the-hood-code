from collections import Counter

import keras
from keras import layers

from vision import build_eyes, build_plain

NAMES = ["T-shirt", "trousers", "pullover", "dress", "coat",
         "sandal", "shirt", "sneaker", "bag", "boot"]

data = keras.datasets.fashion_mnist.load_data()
(X_train, y_train), (X_test, y_test) = data
X_train = X_train[:20000].reshape(-1, 28, 28, 1)
y_train = y_train[:20000]
X_test = X_test.reshape(-1, 28, 28, 1)

def exam(name, model):
    model.fit(X_train, y_train, epochs=5, verbose=0)
    _, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name:20} {accuracy:.1%}")

if __name__ == "__main__":
    shape = (28, 28, 1)
    keras.utils.set_random_seed(0)
    exam("Plain", build_plain(shape, 10))
    keras.utils.set_random_seed(0)
    exam("Eyes, anywhere",
         build_eyes(shape, 10, layers.GlobalMaxPooling2D))
    keras.utils.set_random_seed(0)
    eyes = build_eyes(shape, 10)
    exam("Eyes, Flatten", eyes)

    guesses = eyes.predict(X_test, verbose=0).argmax(axis=1)
    mistakes = Counter((NAMES[real], NAMES[guess])
                       for real, guess in zip(y_test, guesses)
                       if real != guess)
    print("\nMost common mistakes, out of 1,000 of each:")
    for (real, guess), count in mistakes.most_common(4):
        print(f"  {real} called a {guess}: {count}")
