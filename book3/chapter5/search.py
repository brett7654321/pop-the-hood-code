import numpy as np
from read_sign import SPEEDS, read_signs, real_sign

photo = real_sign()
pieces, places = [], []
for w in (80, 115, 150, 210):                   # window sizes
    for y in range(0, photo.shape[0] - w, w // 8):
        for x in range(0, photo.shape[1] - w, w // 8):
            pieces.append(photo[y:y + w, x:x + w])
            places.append((x, y, w))

sure = read_signs(pieces)[:, :4]          # leave out "no sign"
found = sure.max(axis=1) > 0.9
print("Pieces it looked at:", len(pieces))
print("Pieces it called a speed sign:", found.sum())
for speed in range(4):
    count = (found & (sure.argmax(axis=1) == speed)).sum()
    print(f"   {SPEEDS[speed]}: {count}")
on_sign = [abs(x - 196) < 40 and abs(y - 186) < 40
           for x, y, w in places]
print("Of those, on the real sign:", (found & on_sign).sum())
