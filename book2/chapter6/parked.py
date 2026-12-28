from driver import practice, test_drive
from track import TURN, Car

TURN["wait"] = 0       # a new move: sit still

class LazyCar(Car):
    pay = -1           # points for an ordinary move

    def drive(self, move):
        if move == "wait":
            return self.pay, "driving"
        points, news = super().drive(move)
        return (self.pay if points == -1 else points), news

for pay in [-1, 5]:
    LazyCar.pay = pay
    results = []
    for seed in range(10):
        table = practice(seed=seed, car_type=LazyCar)
        car, path, news = test_drive(table, car_type=LazyCar)
        results.append(news)
    print(f"{pay:+} points a move:")
    for news in sorted(set(results)):
        print(f"  {results.count(news)} of 10 {news}")
