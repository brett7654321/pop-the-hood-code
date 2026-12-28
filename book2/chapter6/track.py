import math

# "#" = wall, "." = road, S = start, 1 to 8 = gates, in order
TRACK = ["##########################",
         "#.....1......2.....#######",
         "#.....1......2......######",
         "#..S..1......2.......#####",
         "#.....1......2........####",
         "#8888###########......####",
         "#....###########33333#####",
         "#....###########......####",
         "#....#####............####",
         "#....####.....4.......####",
         "#....####.....4......#####",
         "#7777####.....4.....######",
         "#....####....#############",
         "#....####5555#############",
         "#....####....#############",
         "#.....##.....#############",
         "#......6.....#############",
         "##.....6....##############",
         "###....6...###############",
         "##########################"]
TURN = {"left": -15, "straight": 0, "right": 15}
EYES = [-45, 0, 45]     # left, ahead, right
SPEED = 0.5             # squares per move

class Car:
    def __init__(self, track=TRACK):
        self.track = track
        self.angle = 0        # 0 = facing right
        self.gates = 0        # gates passed so far
        letters = "".join(track)
        numbers = [int(t) for t in letters if t.isdigit()]
        self.last_gate = max(numbers)
        row, column = divmod(letters.index("S"), len(track[0]))
        self.x, self.y = column + 0.5, row + 0.5

    def tile(self, x, y):
        return self.track[int(y)][int(x)]

    def look(self, eye):
        """How far is the wall in this direction?"""
        angle = math.radians(self.angle + eye)
        far = 0
        while far < 8:
            far += 0.25
            if self.tile(self.x + math.cos(angle) * far,
                         self.y + math.sin(angle) * far) == "#":
                break
        return far

    def drive(self, move):
        """Steer and roll. Return points and what happened."""
        self.angle += TURN[move]
        self.x += math.cos(math.radians(self.angle)) * SPEED
        self.y += math.sin(math.radians(self.angle)) * SPEED
        tile = self.tile(self.x, self.y)
        if tile == "#":
            return -100, "crashed"
        if tile == str(self.gates + 1):   # next gate only
            self.gates += 1
            if self.gates == self.last_gate:
                return 100, "finished"
            return 20, "driving"
        return -1, "driving"
