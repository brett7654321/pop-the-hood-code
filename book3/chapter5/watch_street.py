import sys
from collections import Counter
import cv2
from detector import find_things
from street import get_photo

def draw(photo, things):
    photo = photo.copy()
    for name, sure, (x, y, w, h) in things:
        cv2.rectangle(photo, (x, y), (x + w, y + h),
                      (0, 0, 255), 2)
        cv2.putText(photo, name, (x, max(y - 5, 12)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                    (0, 0, 255), 2)
    return photo

if __name__ == "__main__":
    if len(sys.argv) > 1:
        photo = cv2.imread(sys.argv[1])      # your own photo
    else:
        photo = get_photo("6a23839d173029a4")
    things = find_things(photo)
    for name, count in Counter(t[0] for t in things).items():
        print(f"{count:2} {name}")
    print("\nThe three it's surest about:")
    for name, sure, box in things[:3]:
        print(f"   {name:14} {sure:.0%}  box {box}")
    cv2.imwrite("street.png", draw(photo, things))
