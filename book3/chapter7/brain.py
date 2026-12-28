import keras
import numpy as np
from keras import layers
from track import EYES, Car

class SmartCar(Car):
    """The car from Book 2, with exact distances."""
    MOVES = ["left", "straight", "right"]

    def senses(self):
        return [self.look(eye) / 8 for eye in EYES]   # 0 to 1

def new_brain(car_type=SmartCar, width=32):
    """In: what the car senses. Out: a score for each move."""
    brain = keras.Sequential([
        layers.Input(shape=(len(car_type().senses()),)),
        layers.Dense(width, activation="relu"),
        layers.Dense(width, activation="relu"),
        layers.Dense(len(car_type.MOVES)),    # no softmax!
    ])
    brain.compile(optimizer="adam", loss="mse")
    return brain

if __name__ == "__main__":
    keras.utils.set_random_seed(1)
    brain = new_brain()
    car = SmartCar()
    print("It senses:", car.senses())
    scores = brain(np.array([car.senses()])).numpy()[0]
    for move, score in zip(car.MOVES, scores):
        print(f"   {move:8} {score:6.2f}")
    print("Dials:", brain.count_params())
