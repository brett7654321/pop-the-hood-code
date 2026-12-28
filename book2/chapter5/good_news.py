from learner import train
from maze import MAZE, MOVES

for tries in [1, 5, 20, 500]:
    table, _ = train(tries=tries)
    print(f"After {tries} tries:")
    for r, row in enumerate(MAZE):
        line = ""
        for c, tile in enumerate(row):
            best = max(table.get(((r, c), m), 0) for m in MOVES)
            line += (f"{round(best):5}" if tile in "S."
                     else f"{tile:>5}")
        print(line)
