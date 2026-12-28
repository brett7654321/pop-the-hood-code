import random

from maze import MAZE, MOVES, POINTS, find, step

def best_move(table, place):
    return max(MOVES, key=lambda m: table.get((place, m), 0))

def train(maze=MAZE, tries=500, curiosity=0.1, patience=0.95,
          speed=0.5, points=POINTS, seed=0):
    random.seed(seed)
    table = {}       # (place, move) -> score
    history = []     # steps used on each try
    for _ in range(tries):
        place, over, steps = find(maze, "S"), False, 0
        while not over and steps < 200:
            # 1. Pick a move: explore, or use the best so far
            if random.random() < curiosity:
                move = random.choice(list(MOVES))
            else:
                move = best_move(table, place)

            # 2. Make the move and collect the points
            new, reward, over = step(maze, place, move, points)

            # 3. Points now, plus the best we expect from here
            ahead = 0 if over else max(
                table.get((new, m), 0) for m in MOVES)
            target = reward + patience * ahead

            # 4. Nudge the old score toward the target
            old = table.get((place, move), 0)
            table[place, move] = old + speed * (target - old)
            place, steps = new, steps + 1
        history.append(steps)
    return table, history

def route(table, maze=MAZE, limit=30):
    """Follow the best moves, with no exploring."""
    place, over = find(maze, "S"), False
    path = [place]
    while not over and len(path) <= limit:
        move = best_move(table, place)
        place, _, over = step(maze, place, move)
        path.append(place)
    return path

def draw(path, maze=MAZE):
    for r, row in enumerate(maze):
        print(" ".join("*" if (r, c) in path and tile == "."
                       else tile for c, tile in enumerate(row)))
