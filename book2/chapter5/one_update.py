old = 10          # what the table says about this move
reward = -1       # one step costs a point
ahead = 40        # the best score from the new place
patience = 0.95
speed = 0.5

target = reward + patience * ahead
new = old + speed * (target - old)
print("Target:   ", target)
print("New score:", new)
