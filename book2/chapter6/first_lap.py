from driver import practice, test_drive

for laps in [0, 1, 5, 20, 50, 100, 500]:
    table = practice(laps=laps)
    car, path, news = test_drive(table)
    print(f"{laps:3} practice laps: {news}, passed "
          f"{car.gates} of 8 gates in {len(path) - 1} moves")
