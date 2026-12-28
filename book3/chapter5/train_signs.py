import keras
from signs import SIZE, SPEEDS, make_signs
from vision import build_eyes

keras.utils.set_random_seed(1)
X, y = make_signs(8000, seed=1)
X_exam, y_exam = make_signs(1000, seed=2)

model = build_eyes((SIZE, SIZE, 1), len(SPEEDS))
model.fit(X, y, epochs=10, batch_size=64, verbose=0)
score = model.evaluate(X_exam, y_exam, verbose=0)[1]
print(f"Drawn signs: {score:.1%}")
model.save("signs.keras")
