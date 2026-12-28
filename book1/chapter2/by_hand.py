slope = 5       # feet added for each 1 mph
intercept = -50 # where the line starts

def predict_stop(speed_mph):
    return slope * speed_mph + intercept

for speed in [30, 50, 70]:
    print(f"{speed} mph -> {predict_stop(speed)} feet")
