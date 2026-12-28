import keras
from keras import layers

from crooked import X_crooked, shake
from letters import X_test, X_train, y_test, y_train
from vision import build_eyes

keras.utils.set_random_seed(0)
eyes = build_eyes(shape=(28, 28, 1), choices=26)
model = keras.Sequential(
    [layers.Input(shape=(28, 28, 1))] + shake() + [eyes])
model.compile(optimizer="adam", metrics=["accuracy"],
              loss="sparse_categorical_crossentropy")
model.fit(X_train, y_train, epochs=10, verbose=0)
for name, X in [("Neat", X_test), ("Crooked", X_crooked)]:
    _, accuracy = model.evaluate(X, y_test, verbose=0)
    print(f"{name} letters: {accuracy:.1%}")
eyes.save("reader.keras")     # the trained eyes, no shaking
