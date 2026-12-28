import keras
import camera_car
from camera_car import CameraCar, camera_drive
from train_driver import new_cars, show
from train_eyes import train_eyes

brain = keras.models.load_model("driver_0.keras")
for fog in (0.3, 0.6):
    print(f"Clear-day eyes, fog {fog}:")
    show(camera_drive(brain, new_cars(CameraCar), fog))

print("\nBack to school, with fog:")
train_eyes(fog=0.7, ending="_fog")
load = keras.models.load_model
camera_car.read_light = load("light_fog.keras")
camera_car.read_sign = load("sign_fog.keras")
for fog in (0, 0.3, 0.6):
    print(f"Foggy-day eyes, fog {fog}:")
    show(camera_drive(brain, new_cars(CameraCar), fog))
