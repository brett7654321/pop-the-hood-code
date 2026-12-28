# (has feathers?, can swim?, answer)
animals = [
    ("yes", "no", "Bird"),       # eagle
    ("yes", "yes", "Bird"),      # duck
    ("yes", "yes", "Bird"),      # penguin
    ("no", "yes", "Mammal"),     # dolphin
    ("no", "no", "Mammal"),      # dog
    ("no", "no", "Mammal"),      # cat
]

def mistakes(column):
    """Split on one question, then guess the biggest group."""
    wrong = 0
    for reply in ["yes", "no"]:
        pile = [a[2] for a in animals if a[column] == reply]
        biggest = max(pile.count("Bird"), pile.count("Mammal"))
        wrong += len(pile) - biggest
    return wrong

print("Ask about feathers:", mistakes(0), "mistakes")
print("Ask about swimming:", mistakes(1), "mistakes")
