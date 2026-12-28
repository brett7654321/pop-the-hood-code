import keras
import numpy as np
from borrowed import study, train_head

notes, answers, names, _ = study("animals/practice")
exam_notes, exam_answers, _, _ = study("animals/exam")

print("photos of each   average score")
for amount in [2, 5, 10, 20, 50, 100]:
    scores = []
    for seed in range(3):
        keras.utils.set_random_seed(seed)
        pick = np.concatenate([
            np.random.choice(np.where(answers == animal)[0],
                             amount, replace=False)
            for animal in range(5)])
        head = train_head(notes[pick], answers[pick], epochs=30)
        guesses = head(exam_notes).numpy().argmax(axis=1)
        scores.append((guesses == exam_answers).mean())
    print(f"{amount:14} {np.mean(scores):15.1%}")
