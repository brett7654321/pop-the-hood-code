import joblib
import pandas as pd

price_model, model = joblib.load("lemon_detector.joblib")

car = pd.DataFrame({
    "age_years": [8],
    "thousand_miles": [110],
    "horsepower": [300],
    "owners": [4],
    "accident": [1],
    "price": [20500],
})
fair = price_model.predict(
    car[["age_years", "thousand_miles", "horsepower"]]
)
car["price_gap"] = car["price"] - fair

clues = ["age_years", "thousand_miles", "owners",
         "accident", "price_gap"]
risk = model.predict_proba(car[clues])[0][1]
print(f"Fair price:   ${fair[0]:,.0f}")
print(f"Asking price: ${car['price'][0]:,}")
print(f"Lemon risk:   {risk:.0%}")
print("Verdict:     ",
      "walk away" if risk >= 0.20 else "worth a look")
