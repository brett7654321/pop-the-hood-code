import pandas as pd

from first_ai import model

my_pets = pd.DataFrame({
    "weight_lbs": [11, 70, 16],
    "height_inches": [10, 26, 13],
})
print()
print(model.predict(my_pets))
