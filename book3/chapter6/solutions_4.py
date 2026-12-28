from fast_car import FastCar
from school import school, test_laps
from track import TRACK

class NoSpeedometer(FastCar):
    def senses(self):
        return super().senses()[:3]      # eyes only

for car_type in [FastCar, NoSpeedometer]:
    moves = []
    for seed in range(4):
        brain = school(car_type, days=30, seed=seed)
        news, count = test_laps(brain, car_type, [TRACK])
        moves.append(count[0] if news[0] == "finished" else "X")
    print(f"{car_type.__name__}: {moves}")
