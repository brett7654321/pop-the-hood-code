import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# 1. BUILD THE FLASHCARDS (10 cats, then 10 dogs)
pet_data = {
    "weight_lbs": [8, 10, 7, 12, 9, 11, 6, 13, 8, 10,
                   45, 60, 30, 75, 50, 25, 80, 35, 55, 40],
    "height_inches": [9, 10, 8, 11, 9, 10, 8, 10, 10, 9,
                      22, 25, 18, 28, 24, 16, 30, 20, 23, 21],
    "species": ["Cat"] * 10 + ["Dog"] * 10,
}
df = pd.DataFrame(pet_data)

X = df[["weight_lbs", "height_inches"]]  # the clues
y = df["species"]                        # the answers

# 2. THE GOLDEN RULE: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. CREATE AND TRAIN THE MODEL
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)  # the learning happens here

# 4. GRADE THE FINAL EXAM
accuracy = model.score(X_test, y_test)
print(f"Studied {len(X_train)} pets, tested on {len(X_test)}")
print(f"Final exam accuracy: {accuracy * 100:.0f}%")

# 5. PREDICT BRAND-NEW PETS
new_pets = pd.DataFrame({
    "weight_lbs": [9, 52],
    "height_inches": [9, 23],
})
predictions = model.predict(new_pets)
print("Mystery pet 1 (9 lbs, 9 in):  ", predictions[0])
print("Mystery pet 2 (52 lbs, 23 in):", predictions[1])
