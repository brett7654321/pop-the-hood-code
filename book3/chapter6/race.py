from fast_car import FastCar
from school import school, test_laps
from track import TRACK
from tracks import NEW_TRACKS

ALL = {"practice": TRACK, **NEW_TRACKS}

def race(tracks, name):
    """Train four fast drivers. Test them on every track."""
    print("driver" + "".join(f"{n:>10}" for n in ALL))
    for seed in range(4):
        brain = school(FastCar, tracks, days=30, seed=seed)
        brain.save(f"{name}_{seed}.keras")
        results = zip(*test_laps(brain, FastCar, ALL.values()))
        row = [moves if news == "finished" else "X"
               for news, moves in results]
        print(f"{seed:6}" + "".join(f"{r:>10}" for r in row))

if __name__ == "__main__":
    print("Moves to finish (X = didn't finish)")
    race([TRACK], "fast")
