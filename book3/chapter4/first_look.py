import sys
import numpy as np
import keras
from keras.applications import mobilenet_v2

brain = keras.applications.MobileNetV2()     # borrowed!

def look(path):
    photo = keras.utils.load_img(path, target_size=(224, 224))
    batch = np.array([keras.utils.img_to_array(photo)])
    batch = mobilenet_v2.preprocess_input(batch)
    guesses = brain.predict(batch, verbose=0)
    print(path)
    for _, name, sure in mobilenet_v2.decode_predictions(
            guesses, top=3)[0]:
        print(f"   {sure:4.0%} {name}")

exam = "animals/exam/"
photos = sys.argv[1:] or [exam + "bird/0f2a8089b4611dfd.jpg",
                          exam + "dog/05c3c700b1787c73.jpg",
                          exam + "deer/8107b7dc694df8d0.jpg"]
for path in photos:
    look(path)
