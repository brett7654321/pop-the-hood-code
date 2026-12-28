import keras

from signs import make_signs
from vision import build_eyes, build_plain

X_train, y_train = make_signs(count=4000, seed=1)
X_test, y_test = make_signs(count=1000, seed=2)

for name, build in [("Plain", build_plain),
                    ("Eyes", build_eyes)]:
    keras.utils.set_random_seed(0)
    model = build(shape=(32, 32, 1), choices=4)
    model.fit(X_train, y_train, epochs=8, verbose=0)
    _, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name}: {model.count_params():7,} dials, "
          f"exam {accuracy:.1%}")
model.save("signs.keras")      # keep the last one
