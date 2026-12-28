import numpy as np

# A tiny picture: dark (0) on the left, bright (9) on the right
picture = np.array([[0, 0, 0, 9, 9, 9]] * 5)

# A filter that looks for "dark on the left, bright on the right"
edge_filter = np.array([[-1, 0, 1],
                        [-1, 0, 1],
                        [-1, 0, 1]])

def slide(picture, filter):
    """Lay the filter on every 3x3 patch. Multiply and add up."""
    rows, columns = picture.shape
    result = np.zeros((rows - 2, columns - 2))
    for r in range(rows - 2):
        for c in range(columns - 2):
            patch = picture[r:r + 3, c:c + 3]
            result[r, c] = (patch * filter).sum()
    return result

if __name__ == "__main__":
    print(slide(picture, edge_filter).astype(int))
