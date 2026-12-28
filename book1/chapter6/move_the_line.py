from engine_check import X_test, model, report

risks = model.predict_proba(X_test)[:, 1]
for cutoff in [0.5, 0.3, 0.1]:
    print(f"Warn at {cutoff:.0%} risk:")
    report(risks >= cutoff)
