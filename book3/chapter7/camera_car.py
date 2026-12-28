import keras
import numpy as np
from street_car import StreetCar
from views import COLORS, LIMITS, draw_view

read_light = keras.models.load_model("light.keras")
read_sign = keras.models.load_model("sign.keras")

class CameraCar(StreetCar):
    """It only knows what its eyes tell it."""
    def notice(self):
        pass                              # no more peeking

    def believe(self, color, limit):
        """Trust the latest look."""
        self.color = COLORS[color.argmax()]
        self.next_limit = LIMITS[limit.argmax()]

def camera_drive(brain, cars, fog=0, limit=200):
    """Look, think, drive. Return how each trip ended."""
    news = ["driving"] * len(cars)
    for _ in range(limit):
        going = [i for i, n in enumerate(news) if n == "driving"]
        near = [cars[i] for i in going if cars[i].meters <= 120]
        if near:                                 # the eyes
            views = np.array([
                draw_view(car.light(), car.sign(1),
                          car.meters, fog)
                for car in near])
            for car, color, sign in zip(near, read_light(views),
                                        read_sign(views)):
                car.believe(color.numpy(), sign.numpy())
        if not going:
            break
        scores = brain(np.array(                 # the brain
            [cars[i].senses() for i in going])).numpy()
        for i, score in zip(going, scores):      # the pedals
            _, news[i] = cars[i].drive(
                StreetCar.MOVES[score.argmax()])
    return news
