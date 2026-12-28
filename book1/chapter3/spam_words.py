import pandas as pd

from spam_filter import bayes, counter

# How strongly does each word point to spam or normal?
lean = (bayes.feature_log_prob_[1]
        - bayes.feature_log_prob_[0])
words = pd.Series(lean, index=counter.get_feature_names_out())
words = words.sort_values()

print("Most normal:", list(words.index[:6]))
print("Most spammy:", list(words.index[-6:]))
