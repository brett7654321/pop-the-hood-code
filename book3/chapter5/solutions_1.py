def should_brake(road):
    """Stop for a stop sign, or for a light that isn't green."""
    return (road["stop_sign"]
            or road["light"] in ("red", "yellow"))

reports = [
    {"light": "red", "stop_sign": False, "cars": 2},
    {"light": "green", "stop_sign": False, "cars": 5},
    {"light": None, "stop_sign": True, "cars": 0},
    {"light": None, "stop_sign": False, "cars": 1},
]
for road in reports:
    print("BRAKE" if should_brake(road) else "keep going", road)
