import keras
from keras import layers

from letters import ALPHABET, X_test, X_train, y_test, y_train
from vision import build_eyes

for flip in [False, True]:
    keras.utils.set_random_seed(0)
    eyes = build_eyes(shape=(28, 28, 1), choices=26)
    extra = [layers.RandomFlip("horizontal")] if flip else []
    model = keras.Sequential(
        [layers.Input(shape=(28, 28, 1))] + extra + [eyes])
    model.compile(optimizer="adam", metrics=["accuracy"],
                  loss="sparse_categorical_crossentropy")
    model.fit(X_train, y_train, epochs=5, verbose=0)
    right = model.predict(X_test, verbose=0).argmax(1) == y_test
    print(f"Flipping {flip}: {right.mean():.1%}")
    for letter in "JLSZ":
        rows = y_test == ALPHABET.index(letter)
        print(f"  {letter}: {right[rows].mean():.0%}")
