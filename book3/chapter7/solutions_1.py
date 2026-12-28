import random
import keras
from camera_car import CameraCar, camera_drive
from street_car import make_street
from train_driver import show

def long_street(seed):
    """Three streets, end to end: 12 blocks."""
    return [block for part in range(3)
            for block in make_street(5000 + 3 * seed + part)]

random.seed(1)
brain = keras.models.load_model("driver_0.keras")
cars = [CameraCar(long_street(i)) for i in range(100)]
show(camera_drive(brain, cars, limit=600))
