import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_validate
from sklearn.tree import DecisionTreeClassifier

# 600 practice rows; 20% of the answers are random noise
X, y = make_classification(
    n_samples=600, n_features=12, n_informative=5,
    flip_y=0.20, random_state=7
)
depths = list(range(1, 16))
studied, exam = [], []
for depth in depths:
    tree = DecisionTreeClassifier(
        max_depth=depth, random_state=0
    )
    result = cross_validate(
        tree, X, y, cv=5, return_train_score=True
    )
    studied.append(result["train_score"].mean() * 100)
    exam.append(result["test_score"].mean() * 100)

best = depths[exam.index(max(exam))]
print("Best depth:", best)
print(f"Exam score there: {max(exam):.0f}%")
print(f"Deepest tree:     studied {studied[-1]:.0f}%, "
      f"exam {exam[-1]:.0f}%")

plt.plot(depths, studied, "--", label="Data it studied")
plt.plot(depths, exam, label="Exam data")
plt.axvline(best, color="gray", linestyle=":",
            label=f"Best exam score (depth {best})")
plt.xlabel("Tree depth")
plt.ylabel("Score (%)")
plt.title("Too simple, just right, too much")
plt.legend()
plt.savefig("depth.png", dpi=200)
plt.show()
