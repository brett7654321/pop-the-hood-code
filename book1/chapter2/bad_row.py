from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

from used_cars import X_test, X_train, y_test, y_train

def average_miss(answers):
    model = LinearRegression()
    model.fit(X_train, answers)
    return mean_absolute_error(y_test, model.predict(X_test))

# ONE price loses its decimal point:
# $10,128.00 becomes $1,012,800
typo = y_train.copy()
typo.iloc[0] = typo.iloc[0] * 100

print()
print(f"Clean data:  off by ${average_miss(y_train):,.0f}")
print(f"One typo:    off by ${average_miss(typo):,.0f}")
