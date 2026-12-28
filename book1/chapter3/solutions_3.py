from part_failure import X_test, model, y_test

risks = model.predict_proba(X_test)[:, 1]

print()
for cutoff in [0.2, 0.5, 0.8]:
    flagged = risks >= cutoff
    missed = ((y_test == 1) & ~flagged).sum()
    wasted = ((y_test == 0) & flagged).sum()
    print(f"Replace at {cutoff * 100:.0f}% risk: "
          f"{missed:2} failures missed, "
          f"{wasted:2} good pumps replaced")
