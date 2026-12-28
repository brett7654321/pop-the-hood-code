import keras
from keras import layers

from signs import make_signs
from vision import build_eyes, finish

def build_no_pooling(shape, choices):
    return finish(keras.Sequential([
        layers.Input(shape=shape),
        layers.Rescaling(1 / 255),
        layers.Conv2D(16, 3, activation="relu", padding="same"),
        layers.Conv2D(32, 3, activation="relu", padding="same"),
        layers.Flatten(),
    ]), choices)

X_train, y_train = make_signs(count=4000, seed=1)
X_test, y_test = make_signs(count=1000, seed=2)
for name, build in [("With pooling", build_eyes),
                    ("Without it", build_no_pooling)]:
    keras.utils.set_random_seed(0)
    model = build((32, 32, 1), 4)
    model.fit(X_train, y_train, epochs=8, verbose=0)
    _, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name}: {model.count_params():,} dials, "
          f"exam {accuracy:.1%}")
