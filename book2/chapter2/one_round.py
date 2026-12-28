# Lap times in seconds. Which are the pros?
laps = [61, 63, 62, 78, 81, 80, 64, 79]
pins = [61, 63]      # two starting guesses, both poor

for round_number in range(1, 5):
    # 1. Each lap joins its closest pin
    groups = [[], []]
    for lap in laps:
        gaps = [abs(lap - pin) for pin in pins]
        groups[gaps.index(min(gaps))].append(lap)

    # 2. Each pin moves to the middle of its group
    pins = [sum(group) / len(group) for group in groups]
    print(f"Round {round_number}: pins at "
          f"{pins[0]:.1f} and {pins[1]:.1f}")

print("Groups:", groups)
