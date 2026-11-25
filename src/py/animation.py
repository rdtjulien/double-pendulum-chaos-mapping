import matplotlib.pyplot as plt
import polars as pl
from matplotlib.animation import FuncAnimation

path = "data/test.csv"

df = pl.read_csv(path)

x1 = df["x1"].to_list()
x2 = df["x2"].to_list()

y1 = df["y1"].to_list()
y2 = df["y2"].to_list()


fps = 120
interval = 1000 / fps

# https://matplotlib.org/stable/gallery/animation/double_pendulum.html
fig = plt.figure(figsize=(5, 4))
ax = fig.add_subplot(autoscale_on=False, xlim=(-2, 2), ylim=(-2, 2))
ax.set_aspect("equal")
ax.grid()

(line,) = ax.plot([], [], "o-", lw=2)


def animate(i):
    thisx = [0, x1[i], x2[i]]
    thisy = [0, y1[i], y2[i]]

    line.set_data(thisx, thisy)
    return (line,)


anim = FuncAnimation(fig, animate, frames=len(x1), interval=interval, blit=True)
plt.show()
