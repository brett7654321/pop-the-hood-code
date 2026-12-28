from detector import find_things
from light_color import by_color
from street import get_photo

def report(photo):
    """Boil a whole photo down to what a driver needs."""
    road = {"light": None, "stop_sign": False,
            "cars": 0, "people": 0}
    biggest = 0
    for name, sure, (x, y, w, h) in find_things(photo):
        if name in ("car", "truck", "bus"):
            road["cars"] += 1
        elif name == "person":
            road["people"] += 1
        elif name == "stop sign":
            road["stop_sign"] = True
        elif name == "traffic light" and w * h > biggest:
            biggest = w * h
            road["light"] = by_color(photo[y:y + h, x:x + w])
    return road

if __name__ == "__main__":
    for name in ["6a23839d173029a4", "3b17ab5107bef9bb",
                 "e9a622da36f44229", "76d7d9a132c3c1d6"]:
        print(report(get_photo(name)))
