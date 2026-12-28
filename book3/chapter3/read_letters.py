import keras

from letters import X_test, X_train, y_test, y_train
from vision import build_eyes

keras.utils.set_random_seed(0)
model = build_eyes(shape=(28, 28, 1), choices=26)
model.fit(X_train, y_train, epochs=5, verbose=0)
_, accuracy = model.evaluate(X_test, y_test, verbose=0)
print(f"Final exam: {accuracy:.1%}")
model.save("neat.keras")
