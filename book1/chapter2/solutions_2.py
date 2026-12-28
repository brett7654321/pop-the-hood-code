from used_cars import X_test, guesses, y_test

results = X_test.copy()
results["price"] = y_test
results["guess"] = guesses.round()
results["miss"] = (results["price"] - results["guess"]).abs()

print()
worst = results.sort_values("miss", ascending=False).head(3)
print(worst.to_string(index=False))
