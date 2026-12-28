import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

messages = ["free tires", "race on Friday", "free free free"]

counter = CountVectorizer()
counts = counter.fit_transform(messages)

table = pd.DataFrame(
    counts.toarray(),
    columns=counter.get_feature_names_out(),
)
print(table)
