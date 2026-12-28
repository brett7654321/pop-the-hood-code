import numpy as np

letter_t = np.array([
    [16, 16, 16, 16, 16],
    [ 0,  0, 16,  0,  0],
    [ 0,  0, 16,  0,  0],
    [ 0,  0, 16,  0,  0],
    [ 0,  0, 16,  0,  0],
])
print("As a grid:", letter_t.shape)

flat = letter_t.flatten()
print("Flattened:", flat.shape)
print("First ten:", flat[:10])
