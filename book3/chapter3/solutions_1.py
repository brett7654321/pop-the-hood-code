for right in [0.90, 0.95, 0.99]:
    chances = [f"{right ** length:.0%}" for length in [3, 5, 8]]
    print(f"{right:.0%} per letter:  3, 5, 8 letters:", *chances)
