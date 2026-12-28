import matplotlib.pyplot as plt
from views import make_views

fig, boxes = plt.subplots(2, 5, figsize=(10, 3.3))
clear = make_views(5, seed=3)[0]
foggy = make_views(5, seed=8, fog=0.9)[0]
for box, view in zip(boxes.flat, [*clear, *foggy]):
    box.imshow(view)
    box.axis("off")
plt.tight_layout()
plt.savefig("views.png", dpi=150)
plt.show()
