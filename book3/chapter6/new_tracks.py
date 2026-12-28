import keras
import driver
from brain import SmartCar
from school import test_laps
from tracks import NEW_TRACKS

brains = [keras.models.load_model(f"driver_{seed}.keras")
          for seed in range(5)]
notebooks = [driver.practice(seed=seed) for seed in range(5)]

print("Finished, out of 5:")
print("track     notebook   network")
for name, track in NEW_TRACKS.items():
    old = sum(driver.test_drive(table, track)[2] == "finished"
              for table in notebooks)
    new = sum(test_laps(brain, SmartCar, [track])[0][0]
              == "finished" for brain in brains)
    print(f"{name:9} {old:8} {new:9}")
