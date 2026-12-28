from read_digits import model

drawing = [
    "..####..",
    ".##..##.",
    ".....##.",
    "...###..",
    ".....##.",
    ".....##.",
    ".##..##.",
    "..####..",
]
pixels = []
for row in drawing:
    for mark in row:
        pixels.append(16 if mark == "#" else 0)

print("The AI reads:", model.predict([pixels])[0])
votes = model.predict_proba([pixels])[0]
print(f"Votes for that answer: {max(votes) * 100:.0f}%")
