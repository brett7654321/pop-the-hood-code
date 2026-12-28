import keras
import numpy as np
from borrowed import study, train_head

keras.utils.set_random_seed(1)
notes, answers, _, _ = study("animals/practice")
odd_notes, odd, kinds, _ = study("strangers/practice")

# Four kinds go in the new group. The other four stay secret.
shown = ["car", "coffee cup", "horse", "lion"]
use = np.isin(odd, [kinds.index(name) for name in shown])
head = train_head(
    np.concatenate([notes, odd_notes[use]]),
    np.concatenate([answers, np.full(use.sum(), 5)]))

exam_notes, exam_answers, _, _ = study("animals/exam")
score = head.evaluate(exam_notes, exam_answers, verbose=0)[1]
print(f"Our five animals: {score:.1%} right")

print("\nCalled 'something else':")
test_notes, test, kinds, _ = study("strangers/exam")
guesses = head.predict(test_notes, verbose=0).argmax(axis=1)
for k, name in enumerate(kinds):
    caught = (guesses[test == k] == 5).mean()
    note = "practiced" if name in shown else "never seen"
    print(f"   {name:10} {caught:4.0%}  ({note})")
