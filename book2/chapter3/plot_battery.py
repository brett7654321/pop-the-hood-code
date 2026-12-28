import matplotlib.pyplot as plt

from neighbor_monitor import healthy, limit, live, loneliness

alarm = loneliness(live) > limit
plt.scatter(healthy["amps"], healthy["volts"], s=10,
            color="lightgray", label="Healthy readings")
plt.scatter(live["amps"][~alarm], live["volts"][~alarm],
            color="tab:blue", s=60, label="Live: ok")
plt.scatter(live["amps"][alarm], live["volts"][alarm],
            color="tab:red", marker="X", s=90,
            label="Live: ALARM")
for time in live.index[alarm]:
    plt.annotate(time, live.loc[time, ["amps", "volts"]],
                 xytext=(8, 4), textcoords="offset points")
plt.xlabel("Current (amps)")
plt.ylabel("Voltage (volts)")
plt.title("Battery check")
plt.legend(loc="lower right")
plt.savefig("battery.png", dpi=200)
plt.show()
