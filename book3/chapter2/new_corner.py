import keras
from keras import layers

from signs import make_signs
from vision import build_eyes

# Practice only with signs on the left side of the picture
X_train, y_train = make_signs(4000, seed=3, left=6, right=12)
on_left = make_signs(1000, seed=5, left=6, right=12)
on_right = make_signs(1000, seed=4, left=20, right=26)

for ending in [layers.Flatten, layers.GlobalMaxPooling2D]:
    keras.utils.set_random_seed(0)
    model = build_eyes((32, 32, 1), 4, ending)
    model.fit(X_train, y_train, epochs=8, verbose=0)
    print(f"{ending.__name__}: {model.count_params():,} dials")
    for side, (X, y) in [("left", on_left), ("right", on_right)]:
        _, accuracy = model.evaluate(X, y, verbose=0)
        print(f"  signs on the {side}: {accuracy:.1%}")
