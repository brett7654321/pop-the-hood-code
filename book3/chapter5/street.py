import urllib.request
from pathlib import Path
import cv2

PHOTOS = "https://open-images-dataset.s3.amazonaws.com/"

def get_photo(name, part="test"):
    """Fetch one Open Images photo. Keep it for next time."""
    path = Path("street", f"{name}.jpg")
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(f"{PHOTOS}{part}/{name}.jpg",
                                   path)
    photo = cv2.imread(str(path))
    shrink = 800 / max(photo.shape[:2])
    return cv2.resize(photo, None, fx=shrink, fy=shrink,
                      interpolation=cv2.INTER_AREA)
