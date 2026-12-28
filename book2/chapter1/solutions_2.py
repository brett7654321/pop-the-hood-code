from find_twin import X, X_scaled, scaler

def undo(scaled_rows):
    first = scaler.inverse_transform(scaled_rows)[0]
    return [round(float(value)) for value in first]

print("Scaled:  ", X_scaled[0].round(2))
print("Undone:  ", undo(X_scaled))
print("Original:", X.iloc[0].tolist())

# A scaled car somebody hands you
mystery = [[-1.0, -0.5, 2.0]]
print("Mystery: ", undo(mystery))
