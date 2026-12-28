import random

# Hidden from the hungry customer: how good each truck is
TRUE_SCORE = {"Tacos": 6, "Burgers": 5, "Noodles": 8}

def eat_for_100_days(curiosity):
    average = {truck: 0.0 for truck in TRUE_SCORE}
    visits = {truck: 0 for truck in TRUE_SCORE}
    for day in range(100):
        if random.random() < curiosity:
            truck = random.choice(list(TRUE_SCORE))  # explore
        else:
            truck = max(average, key=average.get)    # favorite
        meal = random.gauss(TRUE_SCORE[truck], 1)
        visits[truck] += 1
        average[truck] += (meal - average[truck]) / visits[truck]
    return visits

for curiosity in [0.0, 0.1, 1.0]:
    random.seed(2)
    visits = eat_for_100_days(curiosity)
    print(f"Curiosity {curiosity:.0%}:", visits)
