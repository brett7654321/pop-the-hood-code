import random
import keras
import matplotlib.pyplot as plt
import numpy as np
from camera_car import CameraCar, camera_drive
from street_car import make_street

class LogCar(CameraCar):
    """Writes down everything it does."""
    def __init__(self, street):
        super().__init__(street)
        self.log = []

    def drive(self, move):
        result = super().drive(move)
        end = sum(b[0] for b in self.street[:self.block + 1])
        if result[1] == "driving":
            self.log.append((end - self.meters, self.speed,
                             self.sign(0), self.light(), move))
        return result

brain = keras.models.load_model("driver_0.keras")
random.seed(4)
np.random.seed(4)
car = LogCar(make_street(1052))
news = camera_drive(brain, [car])
for place, speed, limit, light, move in car.log[::4]:
    print(f"{place:5.0f} m  {speed:2} mph  limit {limit}"
          f"  next light {light:6}  {move}")
print(news[0], "in", 2 * len(car.log), "seconds")

place, speed, limit, light, _ = zip(*car.log)
plt.figure(figsize=(9, 3.5))
plt.step(place, limit, where="post", color="gray", ls="--",
         label="Speed limit")
plt.plot(place, speed, ".-", label="Our car")
end = 0
for meters, _ in car.street:
    end += meters
    plt.axvline(end, color="red", alpha=0.4)
plt.xlabel("Meters down the street (upright lines = lights)")
plt.ylabel("Miles per hour")
plt.legend()
plt.tight_layout()
plt.savefig("trip.png", dpi=200)
plt.show()
