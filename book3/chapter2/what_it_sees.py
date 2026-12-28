import keras
import matplotlib.pyplot as plt

from signs import make_signs

model = keras.models.load_model("signs.keras")
# A shorter network that stops after the first set of filters
first_look = keras.Model(model.inputs, model.layers[1].output)

X, y = make_signs(count=8, seed=1)
picture = X[1:2]                        # a triangle
reports = first_look.predict(picture, verbose=0)[0]
busiest = reports.std(axis=(0, 1)).argsort()[::-1][:6]

fig, axes = plt.subplots(1, 7, figsize=(12, 2.1))
axes[0].imshow(picture[0, :, :, 0], cmap="gray")
axes[0].set_title("Picture")
for box, number in zip(axes[1:], busiest):
    box.imshow(reports[:, :, number], cmap="gray_r")
    box.set_title(f"Filter {number + 1}")
for box in axes:
    box.axis("off")
plt.tight_layout()
plt.savefig("filters.png", dpi=200)
plt.show()
