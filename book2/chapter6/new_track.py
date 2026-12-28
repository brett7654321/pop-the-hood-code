from driver import practice, test_drive
from track import TRACK

FLIPPED = TRACK[::-1]      # upside down: every turn reverses

if __name__ == "__main__":
    cold = warm = 0
    for seed in range(10):
        table = practice(seed=seed)
        car, path, news = test_drive(table, FLIPPED)
        cold += news == "finished"

        # Keep the same notebook and practice on the new track
        practice(FLIPPED, seed=seed, table=table)
        car, path, news = test_drive(table, FLIPPED)
        warm += news == "finished"
    print(f"Never seen it before: {cold} of 10 finish")
    print(f"After practicing it:  {warm} of 10 finish")
