import driver
from track import EYES

def exact(car, eyes=EYES):
    """No rounding into zones: the real distances."""
    return tuple(car.look(e) for e in eyes)

for name, see in [("Four zones", driver.see),
                  ("Exact distances", exact)]:
    driver.see = see
    finished = pages = 0
    for seed in range(10):
        table = driver.practice(seed=seed)
        car, path, news = driver.test_drive(table)
        finished += news == "finished"
        pages += len({seen for seen, move in table})
    print(f"{name}: {finished} of 10 finish, "
          f"about {pages / 10:.0f} pages each")
