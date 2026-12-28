# One row of pixels from a photo: 0 is black, 255 is white.
# A shadow falls across the right-hand side.
row = [210, 208, 60, 205, 200, 130, 128, 20, 126, 125]
paper = [210] * 5 + [130] * 5    # brightness of the paper

cutoff = ["#" if p < 150 else "." for p in row]
compare = ["#" if b - p > 50 else "."
           for p, b in zip(row, paper)]
print("Darker than 150:          ", "".join(cutoff))
print("Darker than nearby paper: ", "".join(compare))
