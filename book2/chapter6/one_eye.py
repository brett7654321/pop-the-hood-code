road = "C.......#"      # C = car, # = wall

def zone(distance):
    """Turn a distance into one of four zones."""
    return min(3, int(distance / 1.5))

for car in [0, 3, 5, 7]:
    distance = road.index("#") - car
    print(f"Wall is {distance} away: zone {zone(distance)}")
