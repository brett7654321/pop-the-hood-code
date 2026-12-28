from driver import practice, test_drive

for name, eyes in [("Left, ahead, right", [-45, 0, 45]),
                   ("Ahead only", [0])]:
    finished = 0
    for seed in range(10):
        table = practice(eyes=eyes, seed=seed)
        car, path, news = test_drive(table, eyes=eyes)
        finished += news == "finished"
    print(f"{name}: {finished} of 10 finish")
