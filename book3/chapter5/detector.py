import urllib.request
from pathlib import Path
import cv2
import numpy as np

FILE = "yolox_s.onnx"
if not Path(FILE).exists():
    urllib.request.urlretrieve(
        "https://github.com/Megvii-BaseDetection/YOLOX/"
        "releases/download/0.1.1rc0/" + FILE, FILE)
yolo = cv2.dnn.readNet(FILE)

# YOLO knows 80 things. These are the first 12.
NAMES = ["person", "bicycle", "car", "motorcycle", "airplane",
         "bus", "train", "truck", "boat", "traffic light",
         "fire hydrant", "stop sign"]
PAGE = 640

# Three grids: 8-pixel squares, 16-pixel squares, and 32
corners, squares = [], []
for square in (8, 16, 32):
    count = PAGE // square
    y, x = np.mgrid[:count, :count]
    corners.append(np.stack([x, y], axis=-1).reshape(-1, 2))
    squares.append(np.full((count * count, 1), square))
corners = np.concatenate(corners)
squares = np.concatenate(squares)

def raw_guesses(photo):
    """One look at the photo. One guess per grid square."""
    shrink = PAGE / max(photo.shape[:2])
    small = cv2.resize(photo, None, fx=shrink, fy=shrink)
    page = np.full((PAGE, PAGE, 3), 114, dtype=np.uint8)
    page[:small.shape[0], :small.shape[1]] = small

    yolo.setInput(cv2.dnn.blobFromImage(page))
    out = yolo.forward()[0]
    middle = (out[:, :2] + corners) * squares / shrink
    size = np.exp(out[:, 2:4]) * squares / shrink
    boxes = np.hstack([middle - size / 2, size])
    scores = out[:, 4:5] * out[:, 5:5 + len(NAMES)]
    return boxes, scores

def find_things(photo, cutoff=0.5):
    """List what it sees: name, how sure, and the box."""
    boxes, scores = raw_guesses(photo)
    sure, kind = scores.max(axis=1), scores.argmax(axis=1)
    keep = cv2.dnn.NMSBoxesBatched(
        boxes.tolist(), sure.tolist(), kind.tolist(),
        cutoff, 0.5)
    boxes = boxes.round().astype(int).clip(0)
    return [(NAMES[kind[i]], float(sure[i]), boxes[i].tolist())
            for i in keep]
