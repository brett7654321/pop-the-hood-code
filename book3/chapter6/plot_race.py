import keras
import matplotlib.pyplot as plt
import numpy as np
from fast_car import FastCar
from track import TRACK

brain = keras.models.load_model("fast_0.keras")
car, news, path = FastCar(), "driving", []
while news == "driving" and len(path) < 200:
    scores = brain(np.array([car.senses()])).numpy()[0]
    _, news = car.drive(car.MOVES[scores.argmax()])
    path.append((car.x, car.y, car.speed))
x, y, speed = zip(*path)

road = [[tile != "#" for tile in row] for row in TRACK]
plt.figure(figsize=(8, 5))
plt.imshow(road, cmap="gray", vmin=-1, vmax=1,
           extent=(0, len(TRACK[0]), len(TRACK), 0))
plt.scatter(x, y, c=speed, cmap="plasma", s=45)
plt.colorbar(label="Speed")
plt.axis("off")
plt.tight_layout()
plt.savefig("race.png", dpi=200)
plt.show()
print(f"{news} in {len(path)} moves, "
      f"average speed {np.mean(speed):.2f}")
