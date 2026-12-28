from detector import find_things, raw_guesses
from overlap import overlap
from street import get_photo

photo = get_photo("6a23839d173029a4")
boxes, scores = raw_guesses(photo)
sure = scores.max(axis=1)
print("Guesses:", len(boxes))
print("At least 50% sure:", (sure >= 0.5).sum())
print("After tidying up:", len(find_things(photo)))

name, _, light = find_things(photo)[0]
same = [b for b, s in zip(boxes, sure)
        if s >= 0.5 and overlap(b, light) > 0.5]
print(f"\nGuesses for that one {name}: {len(same)}")
for box in same[:4]:
    print("  ", box.round().astype(int).tolist())
