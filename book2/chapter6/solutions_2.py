from driver import practice, test_drive

for laps in [10, 25, 50, 100, 200]:
    finished = 0
    for seed in range(10):
        table = practice(laps=laps, seed=seed)
        car, path, news = test_drive(table)
        finished += news == "finished"
    print(f"{laps:3} practice laps: {finished:2} of 10 finish")
