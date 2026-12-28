import numpy as np

from slide_filter import slide

flat_filter = np.array([[-1, -1, -1],
                        [0, 0, 0],
                        [1, 1, 1]])
side_by_side = np.array([[0, 0, 0, 9, 9, 9]] * 5)
top_and_bottom = np.array([[0] * 6] * 3 + [[9] * 6] * 3)

print("Dark left, bright right:")
print(slide(side_by_side, flat_filter).astype(int))
print("Dark top, bright bottom:")
print(slide(top_and_bottom, flat_filter).astype(int))
