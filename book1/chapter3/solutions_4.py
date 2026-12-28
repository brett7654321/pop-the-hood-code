from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

desk = {
    "repair": [
        "my brakes are squealing",
        "engine is making a knocking noise",
        "car will not start this morning",
        "steering shakes at high speed",
    ],
    "parts": [
        "do you have brake pads in stock",
        "I need to order a new air filter",
        "how much is a set of tires",
        "is my turbo in stock yet",
    ],
    "billing": [
        "I was charged twice on my card",
        "please send me a copy of my receipt",
        "can I pay my bill online",
        "my invoice has the wrong total",
    ],
}
texts, labels = [], []
for label, messages in desk.items():
    for message in messages:
        texts.append(message)
        labels.append(label)

counter = CountVectorizer()
model = MultinomialNB()
model.fit(counter.fit_transform(texts), labels)

new = [
    "my engine is making a squealing noise",
    "are new tires in stock",
    "I need a receipt for my bill",
]
for text, answer in zip(
    new, model.predict(counter.transform(new))
):
    print(f"{answer:8} <- {text}")
