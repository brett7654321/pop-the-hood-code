import keras
import street_car
from school import drive
from street_car import StreetCar
from train_driver import new_cars, show

brain = keras.models.load_model("driver_0.keras")
for yellow in (4, 3, 2, 1):
    street_car.SECONDS["yellow"] = yellow
    street_car.SECONDS["red"] = 16 - yellow   # still 36 in all
    print(f"Yellow lasts {yellow} seconds:")
    show(drive(brain, new_cars(StreetCar))[1])
