import numpy as np
from road_report import report
from street import get_photo

photo = get_photo("6a23839d173029a4").astype(float)
np.random.seed(1)
for light in [1, 0.5, 0.2, 0.1, 0.05, 0.03]:
    # A dark photo is dim, and a little grainy
    grain = np.random.normal(0, 3, photo.shape)
    night = np.clip(photo * light + grain, 0, 255)
    print(f"{light:.0%} of daylight")
    print("  ", report(night.astype("uint8")))
