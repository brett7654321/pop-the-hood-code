import keras

from first_net import make_network
from straight_line import X_test, X_train, y_test, y_train

for name, activation in [("With ReLU", "relu"),
                         ("Without it", "linear")]:
    keras.utils.set_random_seed(0)
    model = make_network(activation=activation)
    model.fit(X_train, y_train, epochs=60, verbose=0)
    _, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name}: {accuracy:.1%}")
