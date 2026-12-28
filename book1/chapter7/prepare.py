from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from clean import load_listings

cars = load_listings()
study, exam = train_test_split(
    cars, test_size=0.2, random_state=42,
    stratify=cars["lemon"]
)
study, exam = study.copy(), exam.copy()

# Chapter 2's price model, trained on the study pile only
price_clues = ["age_years", "thousand_miles", "horsepower"]
price_model = LinearRegression()
price_model.fit(study[price_clues], study["price"])

# NEW CLUE: how far is the asking price from a fair price?
for pile in [study, exam]:
    fair = price_model.predict(pile[price_clues])
    pile["price_gap"] = pile["price"] - fair

clues = ["age_years", "thousand_miles", "owners",
         "accident", "price_gap"]

if __name__ == "__main__":
    print(f"Study pile: {len(study)}, exam pile: {len(exam)}")
    print("Average price gap in the study pile:")
    gaps = study.groupby("lemon")["price_gap"].mean()
    print(f"  Good cars: ${gaps[0]:+,.0f}")
    print(f"  Lemons:    ${gaps[1]:+,.0f}")
