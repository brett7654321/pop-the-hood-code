import numpy as np
import matplotlib.pyplot as plt
from borrowed import study

notes, answers, names, paths = study("animals/practice")
exam_notes, exam_answers, _, exam_paths = study("animals/exam")

def closest(note, how_many=3):
    distance = np.linalg.norm(notes - note, axis=1)
    return distance.argsort()[:how_many]

right = [answers[closest(n, 1)[0]] == a
         for n, a in zip(exam_notes, exam_answers)]
print(f"Closest photo is the same animal: {np.mean(right):.1%}")

fig, spots = plt.subplots(3, 4, figsize=(8, 6))
for row, number in zip(spots, [54, 94, 176]):
    twins = closest(exam_notes[number])
    show = [exam_paths[number]] + [paths[i] for i in twins]
    titles = ["New photo", "Closest", "2nd", "3rd"]
    for spot, path, title in zip(row, show, titles):
        spot.imshow(plt.imread(path))
        spot.set_title(title)
        spot.axis("off")
plt.tight_layout()
plt.savefig("look_alikes.png", dpi=150)
plt.show()
