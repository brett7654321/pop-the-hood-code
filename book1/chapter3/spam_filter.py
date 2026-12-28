from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

from messages import NORMAL, SPAM

# 1. THE FLASHCARDS (0 = normal, 1 = spam)
texts = NORMAL + SPAM
labels = [0] * len(NORMAL) + [1] * len(SPAM)

# 2. TURN WORDS INTO NUMBERS
counter = CountVectorizer()
X = counter.fit_transform(texts)

# 3. TRAIN TWO MODELS ON THE SAME DATA
logistic = LogisticRegression().fit(X, labels)
bayes = MultinomialNB().fit(X, labels)

# 4. TEST ON BRAND-NEW MESSAGES
NEW = [
    ("See you at the track on Friday", 0),
    ("Your car is ready, call now to pick it up", 0),
    ("The winner gets a free set of tires", 0),
    ("Claim your free oil change at the shop today", 0),
    ("You won the race! Pick up your prize money", 0),
    ("Click here to claim your free cash", 1),
    ("You are a winner, act now for your reward", 1),
    ("Urgent: click now for a guaranteed prize", 1),
    ("Your warranty has expired, call today", 1),
    ("Lowest rates on car loans, apply today", 1),
]
new_X = counter.transform([text for text, _ in NEW])
logistic_risk = logistic.predict_proba(new_X)[:, 1]
bayes_risk = bayes.predict_proba(new_X)[:, 1]

if __name__ == "__main__":
    print("Real    Logistic  Bayes  Message")
    for i, (text, label) in enumerate(NEW):
        real = "spam" if label == 1 else "normal"
        print(f"{real:7} {logistic_risk[i] * 100:6.0f}%"
              f" {bayes_risk[i] * 100:6.0f}%  {text[:32]}")
