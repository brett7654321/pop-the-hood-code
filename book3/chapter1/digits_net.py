import keras
from keras import layers
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X_train, X_test, y_train, y_test = train_test_split(
    digits.data / 16, digits.target,      # pixels now 0 to 1
    test_size=0.2, random_state=42, stratify=digits.target,
)

if __name__ == "__main__":
    keras.utils.set_random_seed(0)
    model = keras.Sequential([
        layers.Input(shape=(64,)),               # 64 pixels
        layers.Dense(32, activation="relu"),
        layers.Dense(10, activation="softmax"),  # 10 digits
    ])
    model.compile(optimizer="adam", metrics=["accuracy"],
                  loss="sparse_categorical_crossentropy")
    model.fit(X_train, y_train, epochs=40, verbose=0)
    _, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"Final exam: {accuracy:.1%}")

    chances = model.predict(X_test, verbose=0)
    unsure = chances.max(axis=1).argmin()
    for title, row in [("First digit", 0),
                       ("Hardest digit", unsure)]:
        print(f"\n{title}: really a {y_test[row]}")
        for digit in chances[row].argsort()[::-1][:3]:
            print(f"  {digit}: {chances[row][digit]:.0%}")
