import sys
import numpy as np
import keras

names = ["bear", "bird", "cat", "deer", "dog"]
model = keras.models.load_model("animals.keras")

def top_three(path):
    photo = keras.utils.load_img(path, target_size=(224, 224))
    batch = np.array([keras.utils.img_to_array(photo)])
    sure = model.predict(batch, verbose=0)[0]
    best = sure.argsort()[::-1][:3]      # biggest first
    return [(names[i], sure[i]) for i in best]

photos = sys.argv[1:] or [
    "animals/exam/deer/8107b7dc694df8d0.jpg"]
for path in photos:
    print(path)
    for name, sure in top_three(path):
        print(f"   {sure:4.0%} {name:5}", "#" * round(sure * 30))
