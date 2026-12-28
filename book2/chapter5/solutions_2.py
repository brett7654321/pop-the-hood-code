from learner import draw, route, train
from maze import MAZE

trapped = [list(row) for row in MAZE]
trapped[4][2] = "O"
trapped = ["".join(row) for row in trapped]

table, _ = train(trapped)
path = route(table, trapped)
print("Steps:", len(path) - 1)
draw(path, trapped)
