import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# 1. LOAD THE FLASHCARDS FROM A FILE
cars = pd.read_csv("used_cars.csv")
print(cars.head())
print()

clues = ["age_years", "thousand_miles", "horsepower"]
X = cars[clues]
y = cars["price"]

# 2. THE GOLDEN RULE
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. CREATE AND TRAIN
model = LinearRegression()
model.fit(X_train, y_train)

# 4. POP THE HOOD: one dial per clue
print(f"Starting price: ${model.intercept_:,.0f}")
for clue, dial in zip(clues, model.coef_):
    print(f"  {clue:15} {dial:+,.0f} dollars each")

# 5. GRADE THE FINAL EXAM
guesses = model.predict(X_test)
mae = mean_absolute_error(y_test, guesses)
r2 = r2_score(y_test, guesses)

lazy_guesses = [y_train.mean()] * len(y_test)
lazy_mae = mean_absolute_error(y_test, lazy_guesses)

print()
print(f"Average miss (MAE):    ${mae:,.0f}")
print(f"Lazy guesser's miss:   ${lazy_mae:,.0f}")
print(f"R-squared:             {r2:.2f}")

# 6. PRICE A CAR
my_car = pd.DataFrame({
    "age_years": [5],
    "thousand_miles": [60],
    "horsepower": [300],
})
print(f"My car: about ${model.predict(my_car)[0]:,.0f}")
