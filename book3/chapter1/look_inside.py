import keras
import numpy as np

from straight_line import X_test

model = keras.models.load_model("tires.keras")
print("Dials in each layer:",
      [layer.count_params() for layer in model.layers])
print("Dials in total:", model.count_params())

# Now do the network's job by hand, for one lap
signal = X_test[0]
print("\nClues going in:", signal.round(2))
for number, layer in enumerate(model.layers, start=1):
    weights, starts = layer.get_weights()
    score = signal @ weights + starts     # multiply and add up
    if number < 3:
        signal = np.maximum(0, score)     # ReLU
        print(f"Layer {number}: {(signal > 0).sum()} of "
              f"{len(signal)} neurons speak up")
    else:
        signal = 1 / (1 + np.exp(-score))   # sigmoid
print(f"By hand: {signal[0]:.4f}")
print(f"Keras:   "
      f"{model.predict(X_test[:1], verbose=0)[0, 0]:.4f}")
