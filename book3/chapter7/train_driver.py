import random
from collections import Counter
import numpy as np
from school import drive, school
from street_car import StreetCar, make_street

def new_cars(car_type, count=200):
    """Cars on streets that no driver has practiced on."""
    random.seed(1)
    np.random.seed(1)
    return [car_type(make_street(1000 + i))
            for i in range(count)]

def show(news):
    for result, count in Counter(news).most_common():
        print(f"   {count:3} {result}")

if __name__ == "__main__":
    # 20 streets to practice on, and 80 more for the daily test
    streets = [make_street(i) for i in range(100)]
    for seed in range(3):
        brain = school(StreetCar, streets, days=30, seed=seed,
                       width=64)
        brain.save(f"driver_{seed}.keras")
        print(f"Driver {seed}, on 200 new streets:")
        show(drive(brain, new_cars(StreetCar))[1])
