from spam_filter import bayes, counter

tricks = [
    "Click here to claim your free cash",
    "Cl1ck h3re t0 cla1m y0ur fr33 ca$h",
    "free cash claim to here click your",
]
risks = bayes.predict_proba(counter.transform(tricks))[:, 1]
for text, risk in zip(tricks, risks):
    print(f"{risk * 100:3.0f}%  {text}")
