import random
from string import ascii_uppercase

from sklearn.neighbors import KNeighborsClassifier

from draw_letters import draw_letter

random.seed(4)
STUDY_FONTS = ["DejaVuSans", "DejaVuSansMono", "DejaVuSerif",
               "DejaVuSans-Bold"]
NEW_FONT = "DejaVuSansMono-Bold"  # never studied

def make_pile(fonts, copies):
    X, y = [], []
    for letter in ascii_uppercase:  # A to Z
        for font in fonts:
            for _ in range(copies):
                X.append(draw_letter(letter, font))
                y.append(letter)
    return X, y

X_train, y_train = make_pile(STUDY_FONTS, 15)
X_test, y_test = make_pile([NEW_FONT], 15)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

if __name__ == "__main__":
    print("Letters studied:", len(X_train))
    print("Letters on exam:", len(X_test))
    print("Lazy guesser:    4%")
    score = model.score(X_test, y_test)
    print(f"Our model:       {score * 100:.0f}%")

    plate = "BOOSTED"
    pictures = [draw_letter(c, NEW_FONT) for c in plate]
    print("The plate says:", plate)
    print("The AI reads:  ", "".join(model.predict(pictures)))
