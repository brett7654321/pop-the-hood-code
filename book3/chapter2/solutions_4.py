import random

import keras
import numpy as np
from keras import layers
from PIL import Image, ImageDraw

from vision import build_eyes

# Red, yellow, green
COLORS = [(1, 0, 0), (1, 0.8, 0), (0, 0.8, 0.2)]

def make_lights(count, seed):
    random.seed(seed)
    np.random.seed(seed)
    answers = np.array([i % 3 for i in range(count)])
    pictures = []
    for answer in answers:
        dark = random.randint(20, 90)
        picture = Image.new("RGB", (32, 32), (dark, dark, dark))
        x, y = random.randint(6, 26), random.randint(6, 26)
        glow = random.randint(120, 255)
        ink = tuple(int(glow * part) for part in COLORS[answer])
        ImageDraw.Draw(picture).ellipse(
            (x - 5, y - 5, x + 5, y + 5), fill=ink)
        noisy = (np.array(picture)
                 + np.random.normal(0, 15, (32, 32, 3)))
        pictures.append(np.clip(noisy, 0, 255))
    return np.array(pictures), answers

X_train, y_train = make_lights(3000, seed=1)
X_test, y_test = make_lights(1000, seed=2)
for name, depth in [("Color", 3), ("Gray", 1)]:
    if depth == 1:         # average the three colors into one
        X_train = X_train.mean(axis=3, keepdims=True)
        X_test = X_test.mean(axis=3, keepdims=True)
    keras.utils.set_random_seed(0)
    model = build_eyes((32, 32, depth), 3,
                       layers.GlobalMaxPooling2D)
    model.fit(X_train, y_train, epochs=8, verbose=0)
    _, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name}: {accuracy:.1%}")
