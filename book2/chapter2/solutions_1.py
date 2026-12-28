speeds = [32, 88, 35, 91, 30, 94]
pins = [30, 35]

for round_number in range(1, 4):
    slow, fast = [], []
    for speed in speeds:
        if abs(speed - pins[0]) < abs(speed - pins[1]):
            slow.append(speed)
        else:
            fast.append(speed)
    pins = [sum(slow) / len(slow), sum(fast) / len(fast)]
    print(f"Round {round_number}: {slow} and {fast}, "
          f"pins {pins[0]:.1f} and {pins[1]:.1f}")
