import keras
from keras import layers
from vision import build_eyes

def load(folder):
    return keras.utils.image_dataset_from_directory(
        folder, image_size=(128, 128), seed=1, verbose=0)

keras.utils.set_random_seed(1)
practice = load("animals/practice")
exam = load("animals/exam")
print("Animals:", practice.class_names)

model = build_eyes((128, 128, 3), 5,
                   ending=layers.GlobalMaxPooling2D)
model.fit(practice, epochs=15, verbose=0)
score = model.evaluate(exam, verbose=0)[1]
print(f"Lazy guess:            {1 / 5:.1%}")
print(f"Network from scratch:  {score:.1%}")
