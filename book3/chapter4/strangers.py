import keras
import numpy as np

model = keras.models.load_model("animals.keras")
names = np.array(["bear", "bird", "cat", "deer", "dog"])

def look(folder):
    photos = keras.utils.image_dataset_from_directory(
        folder, image_size=(224, 224), shuffle=False, verbose=0)
    answers = np.concatenate([y for _, y in photos])
    return (model.predict(photos, verbose=0), answers,
            photos.class_names)

known, _, _ = look("animals/exam")
odd, kind, kinds = look("strangers/exam")

print("What does it call them?")
for k, name in enumerate(kinds):
    guesses = names[odd[kind == k].argmax(axis=1)]
    word, count = np.unique(guesses, return_counts=True)
    top = count.argmax()
    print(f"   {name:10}  mostly {word[top]:4}"
          f" ({count[top]} of {len(guesses)})")

print("\nIt answers only if it's at least this sure:")
print("cutoff  our animals  strangers")
for cutoff in [0.5, 0.7, 0.9, 0.99]:
    ours = (known.max(axis=1) >= cutoff).mean()
    others = (odd.max(axis=1) >= cutoff).mean()
    print(f"{cutoff:6.0%} {ours:12.0%} {others:10.0%}")
