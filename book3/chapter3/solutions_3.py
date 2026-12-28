import keras

from letters import X_test, y_test

model = keras.models.load_model("reader.keras")
chances = model.predict(X_test, verbose=0)
right = chances.argmax(axis=1) == y_test
for cutoff in [0, 0.5, 0.8, 0.95]:
    sure = chances.max(axis=1) >= cutoff
    print(f"At least {cutoff:4.0%} sure: answers "
          f"{sure.mean():4.0%} of them, "
          f"{right[sure].mean():.1%} right")
