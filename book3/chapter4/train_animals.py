import keras
from borrowed import eyes, study, train_head

keras.utils.set_random_seed(1)
notes, answers, names, _ = study("animals/practice")
print("Notes:", notes.shape)

head = train_head(notes, answers)

exam_notes, exam_answers, _, paths = study("animals/exam")
score = head.evaluate(exam_notes, exam_answers, verbose=0)[1]
print(f"With a borrowed brain: {score:.1%}")
print(f"The brain has {eyes.count_params():,} numbers.")
print(f"We trained only {head.count_params():,}.")

print("\nMistakes:")
sure = head.predict(exam_notes, verbose=0)
for path, answer, s in zip(paths, exam_answers, sure):
    if s.argmax() != answer:
        guess = names[s.argmax()]
        print(f"   {names[answer]:5} called {guess:5}"
              f" {s.max():4.0%} sure  {path[-20:]}")

keras.Sequential([eyes, head]).save("animals.keras")
