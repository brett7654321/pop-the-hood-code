import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from driver import practice, test_drive
from plot_laps import draw_track
from track import TRACK

car, path, news = test_drive(practice())
fig, box = plt.subplots(figsize=(6, 4.6))
draw_track(box, TRACK)
dot, = box.plot([], [], "o", color="red", markersize=9)
trail, = box.plot([], [], color="tab:blue")

def frame(i):
    xs, ys = zip(*path[:i + 1])
    trail.set_data(xs, ys)
    dot.set_data([xs[-1]], [ys[-1]])

movie = FuncAnimation(fig, frame, frames=len(path))
movie.save("lap.gif", writer=PillowWriter(fps=20))
print("Saved lap.gif")
