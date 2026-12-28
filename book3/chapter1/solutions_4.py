import random

import keras
import numpy as np
from keras import layers
from sklearn.linear_model import LinearRegression

random.seed(1)
speed = [random.uniform(15, 85) for _ in range(500)]
# Best near 50 mph, and worse on both sides
mpg = [32 - ((s - 50) / 9) ** 2 + random.gauss(0, 1)
       for s in speed]
X = (np.array(speed).reshape(-1, 1) - 50) / 20     # scaled
y = np.array(mpg)
X_train, X_test = X[:400], X[400:]
y_train, y_test = y[:400], y[400:]

def miss(guesses):
    return np.abs(guesses - y_test).mean()

line = LinearRegression().fit(X_train, y_train)
by_line = line.predict(X_test)
print(f"Lazy guess:     off by {miss(y_train.mean()):.1f} mpg")
print(f"Straight line:  off by {miss(by_line):.1f} mpg")

keras.utils.set_random_seed(0)
model = keras.Sequential([
    layers.Input(shape=(1,)),
    layers.Dense(16, activation="relu"),
    layers.Dense(16, activation="relu"),
    layers.Dense(1),              # no activation: any number
])
model.compile(optimizer="adam", loss="mse")
model.fit(X_train, y_train, epochs=150, verbose=0)
guesses = model.predict(X_test, verbose=0)[:, 0]
print(f"Neural network: off by {miss(guesses):.1f} mpg")
