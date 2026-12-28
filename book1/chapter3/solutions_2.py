from spam_filter import bayes, counter

mine = [
    "Want to grab a burger after the race?",
    "Claim your free burger now",
]
risks = bayes.predict_proba(counter.transform(mine))[:, 1]
for text, risk in zip(mine, risks):
    print(f"{risk * 100:3.0f}%  {text}")
