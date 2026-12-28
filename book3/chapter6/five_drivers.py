from brain import SmartCar
from school import school, test_laps
from track import TRACK

if __name__ == "__main__":
    for seed in range(5):
        brain = school(seed=seed)
        news, moves = test_laps(brain, SmartCar, [TRACK])
        print(f"Driver {seed}: {news[0]} in {moves[0]} moves")
        brain.save(f"driver_{seed}.keras")
