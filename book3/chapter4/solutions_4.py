import numpy as np
from borrowed import study

notes, answers, _, _ = study("animals/practice")
exam_notes, _, _, _ = study("animals/exam")
odd_notes, odd, kinds, _ = study("strangers/exam")

def even(n):
    """Scale every photo's notes to the same total length."""
    return n / np.linalg.norm(n, axis=1, keepdims=True)

def loneliness(new_notes):
    """How far is each photo from its closest practice photo?"""
    return np.array([
        np.linalg.norm(even(notes) - note, axis=1).min()
        for note in even(new_notes)])

ours = loneliness(exam_notes)
strangers = loneliness(odd_notes)

# Pick the limit so that 90% of our own animals get through
limit = np.percentile(ours, 90)
print(f"Strangers let in: {(strangers <= limit).mean():.0%}")
for k, name in enumerate(kinds):
    let_in = (strangers[odd == k] <= limit).mean()
    print(f"   {name:10} {let_in:4.0%}")
