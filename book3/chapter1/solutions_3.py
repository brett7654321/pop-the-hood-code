import keras

from first_net import make_network
from straight_line import X_test, X_train, y_test, y_train

for neurons in [1, 2, 4, 8]:
    scores = []
    for seed in range(3):
        keras.utils.set_random_seed(seed)
        model = make_network(neurons=neurons)
        model.fit(X_train, y_train, epochs=60, verbose=0)
        _, accuracy = model.evaluate(X_test, y_test, verbose=0)
        scores.append(f"{accuracy:.1%}")
    print(f"Neurons per layer: {neurons}  Scores:", *scores)
