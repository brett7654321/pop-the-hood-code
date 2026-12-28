import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score

from costs import BAD_BUY, cost_per_car
from prepare import clues, exam, price_model, study

CUTOFF = 0.20  # chosen from the scoreboard, not from the exam

model = LogisticRegression(max_iter=5000)
model.fit(study[clues], study["lemon"])

lemon = exam["lemon"]
risk = model.predict_proba(exam[clues])[:, 1]
walk_away = risk >= CUTOFF

if __name__ == "__main__":
    caught = ((lemon == 1) & walk_away).sum()
    print(f"Lemons caught: {caught} of {lemon.sum()}")
    print(f"Recall:    {recall_score(lemon, walk_away):.0%}")
    print(f"Precision: {precision_score(lemon, walk_away):.0%}")
    before = lemon.mean() * BAD_BUY
    after = cost_per_car(lemon, risk, CUTOFF)
    print(f"Buy everything: ${before:,.0f} per car")
    print(f"With the model: ${after:,.0f} per car")

    # Save both models so we can use them tomorrow
    joblib.dump((price_model, model), "lemon_detector.joblib")
    print("Saved to lemon_detector.joblib")
