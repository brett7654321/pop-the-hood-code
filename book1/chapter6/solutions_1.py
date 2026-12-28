caught, missed, false_alarms, fine = 40, 10, 60, 890

total = caught + missed + false_alarms + fine
print(f"Accuracy:  {(caught + fine) / total:.0%}")
print(f"Precision: {caught / (caught + false_alarms):.0%}")
print(f"Recall:    {caught / (caught + missed):.0%}")
