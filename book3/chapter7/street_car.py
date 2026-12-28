import random

LIMITS = [25, 35, 55]
SECONDS = {"green": 20, "yellow": 4, "red": 12}

def make_street(seed):
    """Four blocks: how long, and the speed limit."""
    dice = random.Random(seed)
    street, last = [], None
    for _ in range(4):
        limit = dice.choice([s for s in LIMITS if s != last])
        street.append((dice.randint(200, 350), limit))
        last = limit
    return street

class StreetCar:
    MOVES = ["brake", "coast", "gas"]

    def __init__(self, street=None):
        self.street = street or make_street(0)
        self.block = 0
        self.meters = self.street[0][0]   # to the next light
        self.speed = 0
        self.clock = random.randrange(36)
        self.tickets = 0
        self.color = "green"              # what the car *thinks*
        self.limit = self.next_limit = self.street[0][1]
        self.notice()

    def light(self):
        """The real color of the next light."""
        now = (self.clock + 13 * self.block) % 36
        for color, seconds in SECONDS.items():
            if now < seconds:
                return color
            now -= seconds

    def sign(self, ahead):
        """The real speed limit, here or one block ahead."""
        block = min(self.block + ahead, len(self.street) - 1)
        return self.street[block][1]

    def look(self):
        """Perfect eyes, for now."""
        return self.light(), self.sign(1)

    def notice(self):
        if self.meters <= 120:           # close enough to see
            self.color, self.next_limit = self.look()

    def senses(self):
        return [self.speed / 60, self.limit / 60,
                self.next_limit / 60, self.meters / 100,
                float(self.color == "yellow"),
                float(self.color == "red")]

    def drive(self, move):
        """Hold the pedal for two seconds."""
        change = {"brake": -10, "coast": 0, "gas": 5}[move]
        for _ in range(2):
            self.speed += change
            self.speed = max(0, min(65, self.speed))
            self.meters -= self.speed * 0.447
            if self.meters <= 0:
                if self.light() == "red":
                    return -300, "ran a red light"
                self.block += 1
                if self.block == len(self.street):
                    if self.tickets:
                        return 0, "finished with a ticket"
                    return 0, "finished"
                self.meters += self.street[self.block][0]
                self.limit, self.color = self.next_limit, "green"
            self.clock += 1
        self.notice()
        if self.speed > self.sign(0):
            self.tickets += 1
            return -20, "driving"
        return 10 * self.speed / self.sign(0) - 6, "driving"
