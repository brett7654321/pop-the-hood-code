import keras
from camera_car import CameraCar, camera_drive
from train_driver import new_cars, show

for seed in range(3):
    brain = keras.models.load_model(f"driver_{seed}.keras")
    print(f"Driver {seed}, using its own eyes:")
    show(camera_drive(brain, new_cars(CameraCar)))
