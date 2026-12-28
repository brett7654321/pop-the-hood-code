import random

# S = start, P = package, D = door, # = wall
MAP = ["D..#.",
       ".#...",
       "S..#P"]
MOVES = {"up": (-1, 0), "down": (1, 0),
         "left": (0, -1), "right": (0, 1)}

def step(place, carrying, move):
    r = place[0] + MOVES[move][0]
    c = place[1] + MOVES[move][1]
    if not (0 <= r < 3 and 0 <= c < 5) or MAP[r][c] == "#":
        r, c = place
    if MAP[r][c] == "P" and not carrying:
        return (r, c), True, 20, False     # picked it up
    if MAP[r][c] == "D" and carrying:
        return (r, c), True, 50, True      # delivered!
    return (r, c), carrying, -1, False

def deliver(knows_package, seed, tries=2000):
    random.seed(seed)
    table = {}

    def view(place, carrying):
        """What the driver can see when choosing a move."""
        return (place, carrying) if knows_package else place

    def best(seen):
        return max(MOVES, key=lambda m: table.get((seen, m), 0))

    for attempt in range(tries + 1):
        testing = attempt == tries   # last run: no exploring
        place, carrying, over, steps = (2, 0), False, False, 0
        while not over and steps < 100:
            seen = view(place, carrying)
            move = best(seen)
            if not testing and random.random() < 0.2:
                move = random.choice(list(MOVES))
            place, carrying, reward, over = step(
                place, carrying, move)
            now = view(place, carrying)
            ahead = 0 if over else table.get((now, best(now)), 0)
            old = table.get((seen, move), 0)
            if not testing:
                table[seen, move] = old + 0.2 * (
                    reward + 0.95 * ahead - old)
            steps += 1
    return over, steps

for knows_package in [False, True]:
    results = [deliver(knows_package, s) for s in range(10)]
    done = sum(over for over, _ in results)
    print(f"Knows if it has the package: {knows_package}")
    average = sum(steps for _, steps in results) / 10
    print(f"  Delivered {done} of 10,"
          f" using {average:.0f} steps on average")
