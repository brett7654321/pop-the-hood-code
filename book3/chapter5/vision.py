import keras
from keras import layers

def finish(model, choices):
    """Add the layers that decide, and get ready to train."""
    model.add(layers.Dense(64, activation="relu"))
    model.add(layers.Dense(choices, activation="softmax"))
    model.compile(optimizer="adam", metrics=["accuracy"],
                  loss="sparse_categorical_crossentropy")
    return model

def build_plain(shape, choices):
    """No eyes: just one long list of pixels, like Chapter 1."""
    return finish(keras.Sequential([
        layers.Input(shape=shape),
        layers.Rescaling(1 / 255),       # pixels: 0 to 1
        layers.Flatten(),
    ]), choices)

def build_eyes(shape, choices, ending=layers.Flatten):
    """A network that looks at pictures. Reuse it anywhere."""
    return finish(keras.Sequential([
        layers.Input(shape=shape),
        layers.Rescaling(1 / 255),
        layers.Conv2D(16, 3, activation="relu", padding="same"),
        layers.MaxPooling2D(),
        layers.Conv2D(32, 3, activation="relu", padding="same"),
        layers.MaxPooling2D(),
        ending(),
    ]), choices)
