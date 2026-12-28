import random

from track import EYES, TRACK, TURN, Car

def see(car, eyes=EYES):
    """What each eye sees: 0 = very close, 3 = wide open."""
    return tuple(min(3, int(car.look(e) / 1.5)) for e in eyes)

def best_move(table, seen):
    return max(TURN, key=lambda m: table.get((seen, m), 0))

def practice(track=TRACK, laps=500, eyes=EYES, seed=0,
             table=None, car_type=Car):
    random.seed(seed)
    table = {} if table is None else table
    for _ in range(laps):
        car = car_type(track)
        seen, news = see(car, eyes), "driving"
        for _ in range(400):              # time limit
            move = best_move(table, seen)
            if random.random() < 0.05:    # a little curiosity
                move = random.choice(list(TURN))
            points, news = car.drive(move)

            # The same learning as the maze in Chapter 5
            old, target = table.get((seen, move), 0), points
            if news == "driving":
                new = see(car, eyes)
                best = best_move(table, new)
                target += 0.95 * table.get((new, best), 0)
            table[seen, move] = old + 0.1 * (target - old)
            if news != "driving":
                break
            seen = new
    return table

def test_drive(table, track=TRACK, eyes=EYES, car_type=Car):
    """One lap with no curiosity. Return the car and its path."""
    car = car_type(track)
    path, news = [(car.x, car.y)], "driving"
    while news == "driving" and len(path) <= 400:
        _, news = car.drive(best_move(table, see(car, eyes)))
        path.append((car.x, car.y))
    if news == "driving":
        news = "ran out of time"
    return car, path, news
