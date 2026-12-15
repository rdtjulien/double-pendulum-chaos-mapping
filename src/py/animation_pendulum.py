import imageio_ffmpeg
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import polars as pl
from matplotlib.animation import FFMpegWriter, FuncAnimation


# Get data from csv
def get_data(path):

    df = pl.read_csv(path)

    x1 = df["x1"].to_list()
    x2 = df["x2"].to_list()
    y1 = df["y1"].to_list()
    y2 = df["y2"].to_list()

    t = df["t"].to_list()

    theta1 = df["th1"].to_list()
    theta2 = df["th2"].to_list()

    e_pot = df["e_pot"].to_list()
    e_cin = df["e_cin"].to_list()

    return x1, x2, y1, y2, t, theta1, theta2, e_pot, e_cin


# Plot angles
def map_angles(theta1, theta2):
    plt.scatter(theta1, theta2)
    plt.xlim(-np.pi, np.pi)
    plt.ylim(-np.pi, np.pi)
    plt.title("Mapping angle")
    plt.xlabel("t1")
    plt.ylabel("t2")
    plt.savefig("src/py/plots/img/angles.png")
    plt.close()


# Plot energy of the system
def plot_energy(e_pot, e_cin):
    e_tot = np.array(e_pot) + np.array(e_cin)
    plt.plot(e_pot, label="Epot")
    plt.plot(e_cin, label="Ecin")
    plt.plot(np.array(e_pot) + np.array(e_cin), label="Emec")
    plt.title("Energy double pendulum")
    plt.xlabel("Frames")
    plt.ylabel("Joule [J]")
    plt.savefig("src/py/plots/img/energy.png")
    plt.close()


# Animation of pendulum, angles and energy
def animate_pendulum(x1, x2, y1, y2, theta1, theta2, e_pot, e_cin, t):
    fps = 60
    interval = 1000 / fps

    # https://matplotlib.org/stable/gallery/animation/double_pendulum.html
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(7, 10))

    ax1.set_xlim(-2, 2)
    ax1.set_ylim(-2, 2)
    ax1.set_aspect("equal")
    ax1.set_title("Double Pendulum")
    ax1.grid(True)
    (line,) = ax1.plot([], [], "o-", lw=2)

    ax2.set_title("Angles")
    ax2.set_xlim(-np.pi, np.pi)
    ax2.set_ylim(-np.pi, np.pi)
    ax2.set_xlabel("t1")
    ax2.set_ylabel("t2")
    (theta,) = ax2.plot([], [], ".", lw=1)

    e_tot = np.array(e_pot) + np.array(e_cin)
    ax3.set_xlim(t[0], t[-1])
    ax3.set_ylim(0, np.max(e_tot) * 1.1)
    ax3.set_title("Energy")
    ax3.set_xlabel("Time [s]")
    ax3.set_ylabel("Joule [J]")
    (energy_pot,) = ax3.plot([], [], lw=1, label="E_pot")
    (energy_cin,) = ax3.plot([], [], lw=1, label="E_cin")
    (energy_total,) = ax3.plot([], [], lw=1.5, color="black", label="E_tot")
    ax3.legend()

    def animate(i):

        line.set_data([0, x1[i], x2[i]], [0, y1[i], y2[i]])
        theta.set_data(theta1[:i], theta2[:i])
        energy_pot.set_data(t[:i], e_pot[:i])
        energy_cin.set_data(t[:i], e_cin[:i])
        energy_total.set_data(t[:i], np.array(e_pot[:i]) + np.array(e_cin[:i]))

        return line, theta, energy_pot, energy_cin, energy_total

    # https://arken.nmbu.no/~jonvi/examiner/articles/python.html
    mpl.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
    anim = FuncAnimation(fig, animate, frames=len(x1), interval=interval, blit=True)
    writer = FFMpegWriter(fps=fps)
    anim.save("src/py/plots/video/pendulum.mp4", writer=writer)


def main():
    path = "data/test.csv"
    x1, x2, y1, y2, t, theta1, theta2, e_pot, e_cin = get_data(path)

    plot_energy(e_pot, e_cin)
    map_angles(theta1, theta2)

    animate_pendulum(x1, x2, y1, y2, theta1, theta2, e_pot, e_cin, t)


main()
