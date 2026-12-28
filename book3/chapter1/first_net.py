import keras
from keras import layers

from straight_line import X_test, X_train, y_test, y_train

def make_network(neurons=16, activation="relu"):
    model = keras.Sequential([
        layers.Input(shape=(2,)),                 # 2 clues in
        layers.Dense(neurons, activation=activation),
        layers.Dense(neurons, activation=activation),
        layers.Dense(1, activation="sigmoid"),    # 1 answer out
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy",
                  metrics=["accuracy"])
    return model

if __name__ == "__main__":
    keras.utils.set_random_seed(0)
    model = make_network()
    history = model.fit(X_train, y_train, epochs=60, verbose=0)
    log = history.history
    for epoch in [1, 5, 10, 20, 40, 60]:
        print(f"Epoch {epoch:2}: "
              f"loss {log['loss'][epoch - 1]:.3f}, "
              f"right {log['accuracy'][epoch - 1]:.1%}")
    loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"Final exam: {accuracy:.1%}")
    model.save("tires.keras")
