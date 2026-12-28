import io
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
from PIL import Image

LISTS = "https://storage.googleapis.com/openimages/v5/"
PHOTOS = "https://open-images-dataset.s3.amazonaws.com/test/"

def get(address):
    with urllib.request.urlopen(address, timeout=60) as page:
        return page.read()

def read_list(name, **how):
    """Download a list once, then keep it for next time."""
    if not Path(name).exists():
        Path(name).write_bytes(get(LISTS + name))
    return pd.read_csv(name, **how)

def save_photo(job):
    photo_id, path = job
    if not path.exists():
        data = get(f"{PHOTOS}{photo_id}.jpg")
        photo = Image.open(io.BytesIO(data))
        photo.thumbnail((320, 320))      # small is plenty
        photo.convert("RGB").save(path)

def make_album(folder, groups, practice=100, exam=40):
    """Fill folder/practice and folder/exam with photos."""
    names = read_list("class-descriptions-boxable.csv",
                      header=None, index_col=0)[1]
    boxes = read_list("test-annotations-bbox.csv")
    boxes["name"] = boxes["LabelName"].map(names)
    group_of = {name: group for group in groups
                for name in groups[group]}
    boxes["group"] = boxes["name"].map(group_of)
    boxes = boxes.dropna(subset=["group"])

    # Skip photos that show two of our groups at once
    by_photo = boxes.groupby("ImageID")["group"]
    count = by_photo.transform("nunique")
    size = ((boxes["XMax"] - boxes["XMin"])
            * (boxes["YMax"] - boxes["YMin"]))
    good = boxes[(count == 1) & (size > 0.15)
                 & (boxes["IsDepiction"] == 0)   # no drawings
                 & (boxes["IsGroupOf"] == 0)]    # no herds

    jobs = []
    for group in groups:
        found = good[good["group"] == group]
        ids = sorted(found["ImageID"].unique())
        for i, photo_id in enumerate(ids[:practice + exam]):
            part = "practice" if i < practice else "exam"
            place = Path(folder, part, group)
            place.mkdir(parents=True, exist_ok=True)
            jobs.append((photo_id, place / f"{photo_id}.jpg"))
    with ThreadPoolExecutor(16) as helpers:
        list(helpers.map(save_photo, jobs))
    print(f"{folder}: {len(jobs)} photos, {len(groups)} groups")
