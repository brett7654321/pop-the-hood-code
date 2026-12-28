from driver import practice, test_drive

for seed in range(10):
    car, path, news = test_drive(practice(seed=seed))
    print(f"Driver {seed}: {news} in {len(path) - 1} moves")
