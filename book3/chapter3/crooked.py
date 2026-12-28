import keras
import numpy as np
from keras import layers

from letters import X_test, y_test

def shake():
    """Tilt a picture and slide it around, at random."""
    return [
        layers.RandomRotation(0.08, fill_mode="constant"),
        layers.RandomTranslation(0.12, 0.12,
                                 fill_mode="constant"),
    ]

keras.utils.set_random_seed(99)
X_crooked = np.array(X_test)
for layer in shake():
    X_crooked = np.array(layer(X_crooked, training=True))

if __name__ == "__main__":
    model = keras.models.load_model("neat.keras")
    for name, X in [("Neat", X_test), ("Crooked", X_crooked)]:
        _, accuracy = model.evaluate(X, y_test, verbose=0)
        print(f"{name} letters: {accuracy:.1%}")
