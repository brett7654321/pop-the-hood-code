import math
from brain import SmartCar
from track import TRACK

class FastCar(SmartCar):
    """A car with a gas pedal and a brake."""
    MOVES = ["left", "straight", "right", "gas", "brake"]

    def __init__(self, track=TRACK):
        super().__init__(track)
        self.speed = 0.5

    def senses(self):
        return super().senses() + [self.speed]

    def drive(self, move):
        if move == "gas":
            self.speed = min(1.25, self.speed + 0.25)
        elif move == "brake":
            self.speed = max(0.25, self.speed - 0.25)
        elif move != "straight":
            self.angle += -15 if move == "left" else 15

        # Roll in small steps, so it can't jump over a wall
        points = -1
        steps = round(self.speed / 0.25)
        for _ in range(steps):
            self.x += math.cos(math.radians(self.angle)) * 0.25
            self.y += math.sin(math.radians(self.angle)) * 0.25
            tile = self.tile(self.x, self.y)
            if tile == "#":
                return -100, "crashed"
            if tile == str(self.gates + 1):
                self.gates += 1
                points = 20
                if self.gates == self.last_gate:
                    return 100, "finished"
        return points, "driving"
