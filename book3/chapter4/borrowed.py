import numpy as np
import keras
from keras import layers

# Borrow the network, but leave off its own 1,000 answers
brain = keras.applications.MobileNetV2(
    input_shape=(224, 224, 3), include_top=False, pooling="avg")
brain.trainable = False                # don't change it

eyes = keras.Sequential([
    layers.Input(shape=(224, 224, 3)),
    layers.Rescaling(1 / 127.5, offset=-1),   # pixels: -1 to 1
    brain,
])

def study(folder):
    """Turn every photo in a folder into 1,280 notes."""
    photos = keras.utils.image_dataset_from_directory(
        folder, image_size=(224, 224), shuffle=False, verbose=0)
    notes = eyes.predict(photos, verbose=0)
    answers = np.concatenate([y for _, y in photos])
    return notes, answers, photos.class_names, photos.file_paths

def train_head(notes, answers, epochs=10):
    """Learn to turn notes into answers."""
    head = keras.Sequential([
        layers.Input(shape=(1280,)),
        layers.Dense(64, activation="relu"),
        layers.Dense(answers.max() + 1, activation="softmax"),
    ])
    head.compile(optimizer="adam", metrics=["accuracy"],
                 loss="sparse_categorical_crossentropy")
    head.fit(notes, answers, epochs=epochs, verbose=0)
    return head
