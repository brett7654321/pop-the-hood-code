import keras
from views import make_views
from vision import build_eyes

def train_eyes(fog=0, ending=""):
    """Two networks: one reads the light, one reads the sign."""
    X, color, limit, _ = make_views(4000, seed=1, fog=fog)
    exam, exam_color, exam_limit, meters = make_views(
        1500, seed=2, fog=fog)
    jobs = {"light": (color, exam_color),
            "sign": (limit, exam_limit)}
    for name, (answers, exam_answers) in jobs.items():
        keras.utils.set_random_seed(1)
        eyes = build_eyes((96, 128, 3), 3)
        eyes.fit(X, answers, epochs=5, verbose=0)
        guesses = eyes.predict(exam, verbose=0).argmax(axis=1)
        right = guesses == exam_answers
        print(f"{name} reader: {right.mean():.1%}")
        for near in (0, 40, 80):
            here = (meters >= near) & (meters < near + 40)
            print(f"   {near:2} to {near + 40:3} meters away:"
                  f" {right[here].mean():.1%}")
        eyes.save(f"{name}{ending}.keras")

if __name__ == "__main__":
    train_eyes()
