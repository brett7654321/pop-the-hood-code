# 1 = engine is about to fail, 0 = engine is fine
actual = [1] * 10 + [0] * 990

# The laziest mechanic in town says "fine" every time
guesses = [0] * 1000

right = sum(a == g for a, g in zip(actual, guesses))
caught = sum(a == 1 and g == 1
             for a, g in zip(actual, guesses))
print(f"Accuracy: {right / 1000 * 100:.0f}%")
print(f"Failing engines caught: {caught} of 10")
