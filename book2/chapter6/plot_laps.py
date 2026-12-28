import matplotlib.pyplot as plt

from driver import practice, test_drive
from track import TRACK

def draw_track(box, track):
    for row, line in enumerate(track):
        for column, tile in enumerate(line):
            color = {"#": "dimgray", ".": "white",
                     "S": "lightgreen"}.get(tile, "gold")
            box.add_patch(plt.Rectangle((column, row), 1, 1,
                                        color=color))
    box.set_xlim(0, len(track[0]))
    box.set_ylim(len(track), 0)       # row 0 at the top
    box.set_aspect("equal")
    box.axis("off")

if __name__ == "__main__":
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.6))
    for box, laps in zip(axes, [1, 20, 500]):
        car, path, news = test_drive(practice(laps=laps))
        draw_track(box, TRACK)
        xs, ys = zip(*path)
        box.plot(xs, ys, color="tab:blue", linewidth=2)
        if news == "crashed":
            box.plot(xs[-1], ys[-1], "X", color="red",
                     markersize=12)
        box.set_title(f"Practice laps: {laps} ({news})")
    plt.tight_layout()
    plt.savefig("laps.png", dpi=200)
    plt.show()
