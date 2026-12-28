import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

animals = pd.read_csv("animals.csv")
clues = ["fur", "feathers", "eggs",
         "cold_blooded", "swims", "pounds"]
X = animals[clues]
y = animals["group"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# A small tree that may only ask 2 questions in a row
small = DecisionTreeClassifier(max_depth=2, random_state=0)
small.fit(X_train, y_train)

if __name__ == "__main__":
    lazy = (y_test == y_train.mode()[0]).mean()
    score = small.score(X_test, y_test)
    print(f"Lazy guesser: {lazy * 100:.0f}%")
    print(f"Small tree:   {score * 100:.0f}%")
    print()
    print(export_text(small, feature_names=clues))
