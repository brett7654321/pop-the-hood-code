from spam_filter import NEW, bayes_risk

for cutoff in [0.50, 0.80, 0.95]:
    caught = 0
    good_mail_lost = 0
    for (text, label), risk in zip(NEW, bayes_risk):
        if risk >= cutoff:
            if label == 1:
                caught += 1
            else:
                good_mail_lost += 1
    print(f"Block at {cutoff * 100:.0f}%: "
          f"caught {caught} of 5 spam, "
          f"lost {good_mail_lost} good messages")
