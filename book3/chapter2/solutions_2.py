import keras
from keras import layers

for name, depth, filters in [("Gray, 16 filters", 1, 16),
                             ("Color, 16 filters", 3, 16),
                             ("16 in, 32 filters", 16, 32)]:
    by_hand = (3 * 3 * depth + 1) * filters
    for size in [32, 256]:
        model = keras.Sequential([
            layers.Input(shape=(size, size, depth)),
            layers.Conv2D(filters, 3),
        ])
        print(f"{name}, {size}x{size} picture: by hand "
              f"{by_hand:,}, Keras {model.count_params():,}")
