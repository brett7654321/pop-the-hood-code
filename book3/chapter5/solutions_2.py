from detector import find_things
from street import get_photo

photo = get_photo("6a23839d173029a4")
cars = [thing for thing in find_things(photo)
        if thing[0] in ("car", "truck", "bus")]

# The box is (left, top, width, height), so [3] is the height
cars.sort(key=lambda thing: thing[2][3], reverse=True)
for name, sure, (x, y, w, h) in cars[:3]:
    print(f"{name:6} {h:3} pixels tall")
