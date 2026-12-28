import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

races = pd.read_csv("races.csv")
X = races.drop(columns="winner")  # everything but the answer
y = races["winner"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

tree = DecisionTreeClassifier(random_state=0)
tree.fit(X_train, y_train)

forest = RandomForestClassifier(n_estimators=100, random_state=0)
forest.fit(X_train, y_train)

if __name__ == "__main__":
    lazy = (y_test == y_train.mode()[0]).mean()
    print(f"Lazy guesser: {lazy * 100:.0f}%")
    for name, model in [("One tree: ", tree),
                        ("100 trees:", forest)]:
        score = model.score(X_test, y_test)
        print(f"{name}    {score * 100:.0f}%")

    # Tonight's race: we're lighter, they have more power
    tonight = pd.DataFrame({
        "my_hp": [420], "my_pounds": [2900],
        "my_grip": [8], "my_reaction": [0.30],
        "their_hp": [560], "their_pounds": [3900],
        "their_grip": [6], "their_reaction": [0.35],
    })
    votes = forest.predict_proba(tonight)[0]
    print()
    for winner, share in zip(forest.classes_, votes):
        print(f"Votes for {winner}: {share * 100:.0f}%")
