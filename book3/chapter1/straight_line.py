import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

tires = pd.read_csv("tires.csv")
X_train, X_test, y_train, y_test = train_test_split(
    tires[["temp_f", "psi"]], tires["grip"],
    test_size=0.2, random_state=42, stratify=tires["grip"],
)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

if __name__ == "__main__":
    print(f"Lazy guess (always no): {(y_test == 0).mean():.1%}")
    model = LogisticRegression().fit(X_train, y_train)
    score = model.score(X_test, y_test)
    print(f"Logistic regression:    {score:.1%}")
