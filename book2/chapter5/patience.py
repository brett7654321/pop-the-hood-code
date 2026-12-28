from learner import best_move, train

# Small prize on the left, big one on the right
HALL = ["$..S........F"]
POINTS = {"$": 10, "F": 100}

for patience in [0.5, 0.8, 0.95]:
    table, _ = train(HALL, tries=500, curiosity=0.9,
                     patience=patience, points=POINTS)
    print(f"Patience {patience}: first move is",
          best_move(table, (0, 3)))
