from learner import route, train

print("Curiosity  Last 50 tries  Best route")
for curiosity in [0, 0.1, 0.3, 0.6, 0.9]:
    late, best = [], []
    for seed in range(20):
        table, history = train(curiosity=curiosity, seed=seed)
        late.append(sum(history[-50:]) / 50)
        best.append(len(route(table)) - 1)
    print(f"{curiosity:9.0%} {sum(late) / 20:9.1f} steps"
          f" {sum(best) / 20:6.1f} steps")
