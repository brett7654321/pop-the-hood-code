from learner import draw, route, train

table, history = train()
for attempt in [1, 2, 10, 50, 500]:
    print(f"Try {attempt:3}: {history[attempt - 1]:3} steps")

path = route(table)
print(f"\nBest route: {len(path) - 1} steps")
draw(path)
