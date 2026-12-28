import random

# Each flashcard: (weight in pounds, answer)
cards = [
    (8, "Cat"), (10, "Cat"), (7, "Cat"), (12, "Cat"),
    (9, "Cat"), (45, "Dog"), (60, "Dog"), (30, "Dog"),
    (75, "Dog"), (50, "Dog"),
]

random.seed(3)          # same shuffle every run
random.shuffle(cards)   # mix up the deck

study_pile = cards[:8]  # first 8 cards: training
exam_pile = cards[8:]   # last 2 cards: testing

print("Cards to study:", len(study_pile))
print("Cards on the exam:")
for weight, answer in exam_pile:
    print(f"  {weight} pounds -> {answer}")
