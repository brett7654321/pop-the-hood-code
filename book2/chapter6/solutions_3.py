import track
from driver import practice, test_drive

for speed in [0.5, 0.7, 0.9, 1.1]:
    track.SPEED = speed
    moves, finished = [], 0
    for seed in range(10):
        car, path, news = test_drive(practice(seed=seed))
        if news == "finished":
            finished += 1
            moves.append(len(path) - 1)
    average = sum(moves) / len(moves) if moves else 0
    print(f"Speed {speed}: {finished:2} of 10 finish, "
          f"{average:.0f} moves on average")
