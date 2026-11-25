import matplotlib.pyplot as plt
import polars as pl
from matplotlib.animation import FuncAnimation, FFMpegWriter
import numpy as np
import imageio_ffmpeg
import matplotlib as mpl


def get_data(path):

    df = pl.read_csv(path)

    x1 = df["x1"].to_list()
    x2 = df["x2"].to_list()
    y1 = df["y1"].to_list()
    y2 = df["y2"].to_list()

    t = df["t"].to_list()

    theta1 = df["th1"].to_list()
    theta2 = df["th2"].to_list()

    return x1, x2, y1, y2, t, theta1, theta2


def get_angles(x1, x2, y1, y2):

    l_theta1 = []
    l_theta2 = []

    for i in range(len(x1)):
        l_theta1.append(np.atan2(x1[i], -y1[i]))

        dx = x2[i] - x1[i]
        dy = y2[i] - y1[i]

        l_theta2.append(np.atan2(dx, -dy))

    return l_theta1, l_theta2


def map_angles(theta1, theta2):
    plt.plot(theta1, theta2, label="theta1")

    plt.savefig("src/py/plots/angles.png")


def animate_pendulum(x1, x2, y1, y2):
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

    mpl.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
    anim = FuncAnimation(fig, animate, frames=len(x1), interval=interval, blit=True)
    writer = FFMpegWriter(fps=fps)
    anim.save("src/py/plots/pendulum.mp4", writer=writer)


def main():
    path = "data/test.csv"
    x1, x2, y1, y2, t, theta1, theta2 = get_data(path)

    map_angles(theta1, theta2)

    animate_pendulum(x1, x2, y1, y2)


main()
