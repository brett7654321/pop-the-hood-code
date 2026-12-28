from driver import practice, test_drive

for eyes in [[-45, 45], [0, 45], [-90, 0, 90],
             [-60, -25, 0, 25, 60]]:
    finished = 0
    for seed in range(10):
        table = practice(eyes=eyes, seed=seed)
        car, path, news = test_drive(table, eyes=eyes)
        finished += news == "finished"
    print(f"{finished:2} of 10 finish with eyes at {eyes}")
