import random
from collections import deque
import keras
import numpy as np
from brain import SmartCar, new_brain
from track import TRACK

def drive(brain, cars, curious=0, limit=200):
    """Drive cars side by side. Return every moment, and how
    each car's lap ended."""
    moments = []
    news = ["driving"] * len(cars)
    moves = [0] * len(cars)
    seen = np.array([car.senses() for car in cars])
    for _ in range(limit):
        if "driving" not in news:
            break
        scores = brain(seen).numpy()     # all cars at once
        for i, car in enumerate(cars):
            if news[i] != "driving":
                continue
            move = scores[i].argmax()
            if random.random() < curious:
                move = random.randrange(len(car.MOVES))
            points, news[i] = car.drive(car.MOVES[move])
            moves[i] += 1
            old = seen[i].copy()
            if news[i] == "driving":
                seen[i] = car.senses()
            moments.append((old, move, points / 100,
                            seen[i].copy(),
                            news[i] == "driving"))
    return moments, news, moves

def study(brain, moments):
    """Learn from a shuffled handful of memories."""
    pick = random.sample(moments, min(4000, len(moments)))
    seen, move, points, after, going = map(np.array, zip(*pick))
    best = brain.predict(after, batch_size=1000, verbose=0)
    scores = brain.predict(seen, batch_size=1000, verbose=0)
    scores[np.arange(len(move)), move] = (
        points + 0.95 * best.max(axis=1) * going)
    brain.fit(seen, scores, epochs=2, verbose=0)

def test_laps(brain, car_type, tracks):
    """One careful lap on each track. No curiosity."""
    cars = [car_type(track) for track in tracks]
    _, news, moves = drive(brain, cars, limit=400)
    return news, moves

def school(car_type=SmartCar, tracks=(TRACK,), days=20, seed=0,
           memory=20000, width=32, report=False):
    """Drive, remember, study. Return the best brain."""
    keras.utils.set_random_seed(seed)
    brain = new_brain(car_type, width)
    memories = deque(maxlen=memory)
    best, best_score = brain.get_weights(), (0, 0)
    for day in range(1, days + 1):
        curious = max(0.05, 0.5 - day / days)
        cars = [car_type(tracks[i % len(tracks)])
                for i in range(20)]
        memories.extend(drive(brain, cars, curious)[0])
        study(brain, memories)
        study(brain, memories)

        # Most tracks finished wins. Ties go to the fastest.
        news, moves = test_laps(brain, car_type, tracks)
        score = (news.count("finished"), -sum(moves))
        if score > best_score:
            best, best_score = brain.get_weights(), score
        if report:
            print(f"Day {day:2}: {news[0]} after"
                  f" {moves[0]} moves")
    brain.set_weights(best)
    return brain
