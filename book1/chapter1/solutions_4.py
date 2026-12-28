from racer_or_daily import df

def my_rule(horsepower):
    if horsepower > 330:
        return "Racer"
    else:
        return "Daily"

def my_better_rule(horsepower, weight_lbs):
    if horsepower / weight_lbs * 1000 > 100:
        return "Racer"
    else:
        return "Daily"

right = better_right = 0
for _, car in df.iterrows():
    hp, lbs = car["horsepower"], car["weight_lbs"]
    right += my_rule(hp) == car["kind"]
    better_right += my_better_rule(hp, lbs) == car["kind"]

print()
print(f"Horsepower rule:      {right} of {len(df)}")
print(f"Power-to-weight rule: {better_right} of {len(df)}")
