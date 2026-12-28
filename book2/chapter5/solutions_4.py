import random

import learner
from learner import draw, route, train

BRIDGE = [".......",
          ".......",
          "SOOOOOF"]
normal_step = learner.step

def slippery_step(maze, place, move, points):
    if random.random() < 0.2:     # you slid!
        move = random.choice(["up", "down", "left", "right"])
    return normal_step(maze, place, move, points)

for name, rules in [("Dry", normal_step),
                    ("Slippery", slippery_step)]:
    learner.step = rules
    table, _ = train(BRIDGE, tries=5000, speed=0.1)
    learner.step = normal_step    # draw the plan itself
    path = route(table, BRIDGE)
    print(f"{name}: {len(path) - 1} steps")
    draw(path, BRIDGE)
