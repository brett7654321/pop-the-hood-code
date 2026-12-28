from learner import route, train

MAZE = ["S.C..",
        ".###.",
        "....F"]
for coin in [0, 2, 10]:
    points = {"F": 50, "C": coin} if coin else {"F": 50}
    finished = 0
    for seed in range(10):
        table, _ = train(MAZE, points=points, seed=seed)
        path = route(table, MAZE)
        finished += path[-1] == (2, 4)
    print(f"Coin worth {coin:2}: {finished} of 10 finish")
    print("  ", path[:6])
