import random

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

random.seed(0)

# 1,000 made-up pets with random sizes and COIN-FLIP answers
X = [[random.uniform(5, 80), random.uniform(6, 30)]
     for _ in range(1000)]
y = [random.choice(["Cat", "Dog"]) for _ in range(1000)]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)
model = DecisionTreeClassifier(random_state=0)
model.fit(X_train, y_train)

train_score = model.score(X_train, y_train) * 100
test_score = model.score(X_test, y_test) * 100
print(f"Score on pets it studied:   {train_score:.0f}%")
print(f"Score on pets it never saw: {test_score:.0f}%")
