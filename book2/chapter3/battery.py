import pandas as pd
from sklearn.ensemble import IsolationForest

healthy = pd.read_csv("healthy.csv")
monitor = IsolationForest(contamination=0.01, random_state=0)
monitor.fit(healthy)      # study healthy readings only

live = pd.DataFrame({
    "amps":   [10.0, 45.0, 30.0, 20.0, 5.0, 50.0],
    "volts":  [25.5, 23.8, 19.4, 25.0, 23.4, 23.5],
    "temp_f": [71.0, 77.0, 75.0, 118.0, 71.0, 77.0],
}, index=["10:00", "10:05", "10:10", "10:15", "10:20", "10:25"])

if __name__ == "__main__":
    for time, answer in zip(live.index, monitor.predict(live)):
        row = live.loc[time]
        print(f"{time}  {row['amps']:4.0f} A  {row['volts']} V"
              f"  {row['temp_f']:5} F ",
              "ALARM" if answer == -1 else "ok")
