import cv2
import keras
import numpy as np
from signs import SIZE, SPEEDS
from street import get_photo

reader = keras.models.load_model("signs.keras")

def read_signs(pieces):
    """Read square pieces of a gray photo, all in one go."""
    small = [cv2.resize(p, (SIZE, SIZE),
                        interpolation=cv2.INTER_AREA)
             for p in pieces]
    return reader.predict(np.array(small)[..., None], verbose=0)

def real_sign():
    """This photo was taken sideways, so turn it."""
    photo = get_photo("f5c34a3ee9a0860f")
    photo = cv2.rotate(photo, cv2.ROTATE_90_CLOCKWISE)
    return cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)

if __name__ == "__main__":
    photo = real_sign()
    sign = photo[186:336, 196:346]       # we found it by eye
    for name, sure in zip(SPEEDS, read_signs([sign])[0]):
        print(f"{name:8} {sure:.0%}")
