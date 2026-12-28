import keras

from first_net import make_network
from straight_line import (
    X_test, X_train, scaler, y_test, y_train,
)

# Turn the clues back into degrees and psi
raw_train = scaler.inverse_transform(X_train)
raw_test = scaler.inverse_transform(X_test)

keras.utils.set_random_seed(0)
model = make_network()
model.fit(raw_train, y_train, epochs=60, verbose=0)
_, accuracy = model.evaluate(raw_test, y_test, verbose=0)
print(f"Without scaling: {accuracy:.1%}")
