import numpy as np
from borrowed import study

notes, answers, names, _ = study("animals/practice")
exam_notes, exam_answers, _, _ = study("animals/exam")

# No training: just vote among the closest practice photos
for votes in [1, 5, 15]:
    right = 0
    for note, answer in zip(exam_notes, exam_answers):
        distance = np.linalg.norm(notes - note, axis=1)
        nearest = answers[distance.argsort()[:votes]]
        right += np.bincount(nearest).argmax() == answer
    print(f"{votes:2} votes: {right / len(exam_answers):.1%}")
