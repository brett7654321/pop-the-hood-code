import track
from driver import practice, test_drive
from track import TURN, Car

class RaceCar(Car):
    def drive(self, move):
        if move.endswith("slow"):
            track.SPEED = 0.4
        else:
            track.SPEED = 1.1
        return super().drive(move)

def race(title):
    moves = []
    for seed in range(10):
        table = practice(seed=seed, car_type=RaceCar)
        car, path, news = test_drive(table, car_type=RaceCar)
        if news == "finished":
            moves.append(len(path) - 1)
    average = sum(moves) / len(moves) if moves else 0
    print(f"{title}: {len(moves)} of 10 finish, "
          f"{average:.0f} moves on average")

race("Always fast")
TURN.update({"left slow": -15, "straight slow": 0,
             "right slow": 15})
race("Can slow down")
