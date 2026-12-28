import keras
from camera_car import CameraCar, camera_drive
from train_driver import new_cars, show

class OneLookCar(CameraCar):
    """Reads each sign once, from far away."""
    read_at = None

    def believe(self, color, limit):
        first_answer = self.next_limit
        super().believe(color, limit)
        if self.read_at == self.block:    # already read it
            self.next_limit = first_answer
        self.read_at = self.block

brain = keras.models.load_model("driver_0.keras")
for car_type in (CameraCar, OneLookCar):
    print(car_type.__name__)
    show(camera_drive(brain, new_cars(car_type)))
