from detector import find_things
from light_color import by_color, by_position
from street import get_photo

# We looked at these photos and wrote down the color ourselves
LIGHTS = {
    ("red", "validation"): """5e0a138b32ed3dbf 79445a6e49ee53b9
        ad9a8dc4642fc95f c7b1e6f7c38fa1a0 d7deef955e16cc20
        ee267b62fd17a9b1""",
    ("red", "test"): """5efd8178715f0d89 80baa9ad9e61c6a1
        aa16deaffe1bff25""",
    ("yellow", "test"): "dde9828bc53087c2",
    ("green", "validation"): """1858c0edbff1ae49 2e969144f13eb1dc
        644395d01b541528 71c3eb3687efa946 7f41370fa8018909
        8d1e53413cd9c13f acceb61fd5fd7294""",
    ("green", "test"): "16c912d7bfb98b66 da74bb2b26b1bc3a",
}

def biggest_light(photo):
    """Cut out the biggest traffic light YOLO can find."""
    lights = [box for name, _, box in find_things(photo)
              if name == "traffic light"]
    if not lights:
        return None
    x, y, w, h = max(lights, key=lambda box: box[2] * box[3])
    return photo[y:y + h, x:x + w]

if __name__ == "__main__":
    total = position = color = 0
    for (answer, part), photos in LIGHTS.items():
        for name in photos.split():
            light = biggest_light(get_photo(name, part))
            total += 1
            position += by_position(light) == answer
            guess = by_color(light)
            color += guess == answer
            if guess != answer:
                print(f"By color, a {answer} light"
                      f" looked {guess}")
    print(f"By position: {position} of {total}")
    print(f"By color:    {color} of {total}")
