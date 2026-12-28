import sys
import keras
from borrowed import eyes, study, train_head

folder = sys.argv[1] if len(sys.argv) > 1 else "garage"

keras.utils.set_random_seed(1)
notes, answers, names, _ = study(f"{folder}/practice")
head = train_head(notes, answers)

exam_notes, exam_answers, _, _ = study(f"{folder}/exam")
score = head.evaluate(exam_notes, exam_answers, verbose=0)[1]
print("Groups:", ", ".join(names))
print(f"Lazy guess: {1 / len(names):.1%}")
print(f"Our sorter: {score:.1%}")
keras.Sequential([eyes, head]).save(f"{folder}.keras")
