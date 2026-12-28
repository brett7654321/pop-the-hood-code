import keras
import street_car
from school import drive, school
from street_car import StreetCar, make_street
from train_driver import new_cars, show

street_car.LIMITS = [15, 25, 35, 55]      # a school zone!

brain = keras.models.load_model("driver_0.keras")
print("A driver who has never seen a 15:")
show(drive(brain, new_cars(StreetCar))[1])

streets = [make_street(i) for i in range(100)]
for seed in range(3):
    brain = school(StreetCar, streets, days=30, seed=seed,
                   width=64)
    print(f"Driver {seed}, trained with school zones:")
    show(drive(brain, new_cars(StreetCar))[1])
