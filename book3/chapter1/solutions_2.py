import keras
from keras import layers

for shape in [[2, 8, 1], [2, 16, 16, 1], [64, 32, 10]]:
    by_hand = 0
    model = keras.Sequential([layers.Input(shape=(shape[0],))])
    for inputs, neurons in zip(shape, shape[1:]):
        by_hand += inputs * neurons + neurons
        model.add(layers.Dense(neurons))
    print(f"{shape}: by hand {by_hand:,}, "
          f"Keras says {model.count_params():,}")
