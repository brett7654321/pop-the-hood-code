import keras
import pandas as pd

from straight_line import scaler

model = keras.models.load_model("tires.keras")
laps = pd.DataFrame({
    "temp_f": [190, 130, 250, 190],
    "psi":    [32.0, 32.0, 32.0, 25.0],
})
chances = model.predict(scaler.transform(laps), verbose=0)
for (temp, psi), chance in zip(laps.values, chances[:, 0]):
    print(f"{temp:.0f} F, {psi} psi: {chance:4.0%} sure of grip")
