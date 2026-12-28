import pandas as pd
from sklearn.linear_model import LinearRegression

ev = pd.DataFrame({
    "speed_mph": [55, 60, 65, 70, 75, 80,
                  55, 65, 70, 75, 60, 70],
    "temp_f": [70, 72, 68, 70, 75, 65,
               30, 25, 20, 15, 45, 50],
    "range_miles": [310, 295, 275, 255, 230, 205,
                    250, 215, 190, 165, 265, 235],
})
clues = ["speed_mph", "temp_f"]
model = LinearRegression()
model.fit(ev[clues], ev["range_miles"])

print(f"Each extra mph:     {model.coef_[0]:+.1f} miles")
print(f"Each degree warmer: {model.coef_[1]:+.1f} miles")

trip = pd.DataFrame({"speed_mph": [75], "temp_f": [25]})
print(f"Winter trip: {model.predict(trip)[0]:.0f} miles")
