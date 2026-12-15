import imageio_ffmpeg
import matplotlib as mpl
import matplotlib.animation as animation_pendulum
import matplotlib.pyplot as plt
import numpy as np
import polars as pl
import scipy.integrate
from matplotlib.animation import FFMpegWriter
from numpy import cos, sin

# Read data from csv file
df = pl.read_csv("data/test.csv")

x1_cpp = df["x1"].to_list()
x2_cpp = df["x2"].to_list()
y1_cpp = df["y1"].to_list()
y2_cpp = df["y2"].to_list()
t = df["t"].to_numpy()
theta1_cpp = df["th1"].to_list()
theta2_cpp = df["th2"].to_list()


# Compute the rmse between two pendulum
def rmse(x1, x2):
    return (np.sqrt((x1 - x2) ** 2).mean()).round(2)


# Plot the comparison between two pendulum
def compare(x1, x2, y1, y2, x1_cpp, x2_cpp, y1_cpp, y2_cpp):

    plt.figure(figsize=(14, 10))
    plt.subplot(2, 2, 1)
    plt.plot(t, x1, label="x1 matplotlib")
    plt.plot(t, x1_cpp, label="x1 cpp")
    plt.title(f"x1 comparison, RMSE {rmse(x1, x1_cpp)}")
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.legend()

    plt.subplot(2, 2, 2)
    plt.plot(t, x2, label="x2 matplotlib")
    plt.plot(t, x2_cpp, label="x2 cpp")
    plt.title(f"x2 comparison, RMSE {rmse(x2, x2_cpp)}")
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.legend()

    plt.subplot(2, 2, 3)
    plt.plot(t, y1, label="y1 matplotlib")
    plt.plot(t, y1_cpp, label="y1 cpp")
    plt.title(f"y1 comparison, RMSE {rmse(y1, y1_cpp)}")
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.legend()

    plt.subplot(2, 2, 4)
    plt.plot(t, y2, label="y2 matplotlib")
    plt.plot(t, y2_cpp, label="y2 cpp")
    plt.title(f"y2 comparison, RMSE {rmse(y2, y2_cpp)}")
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.legend()
    plt.savefig("src/py/plots/img/comparison.png")
    plt.show()


# https://matplotlib.org/stable/gallery/animation/double_pendulum.html
# Create a video with two pendulum for comparison

G = 9.81  # acceleration due to gravity, in m/s^2
L1 = 1.0  # length of pendulum 1 in m
L2 = 1.0  # length of pendulum 2 in m
L = L1 + L2  # maximal length of the combined pendulum
M1 = 1.0  # mass of pendulum 1 in kg
M2 = 1.0  # mass of pendulum 2 in kg
t_stop = 2.5  # how many seconds to simulate
history_len = 500  # how many trajectory points to display


def derivs(t, state):
    dydx = np.zeros_like(state)

    dydx[0] = state[1]

    delta = state[2] - state[0]
    den1 = (M1 + M2) * L1 - M2 * L1 * cos(delta) * cos(delta)
    dydx[1] = (
        M2 * L1 * state[1] * state[1] * sin(delta) * cos(delta)
        + M2 * G * sin(state[2]) * cos(delta)
        + M2 * L2 * state[3] * state[3] * sin(delta)
        - (M1 + M2) * G * sin(state[0])
    ) / den1

    dydx[2] = state[3]

    den2 = (L2 / L1) * den1
    dydx[3] = (
        -M2 * L2 * state[3] * state[3] * sin(delta) * cos(delta)
        + (M1 + M2) * G * sin(state[0]) * cos(delta)
        - (M1 + M2) * L1 * state[1] * state[1] * sin(delta)
        - (M1 + M2) * G * sin(state[2])
    ) / den2

    return dydx


# create a time array from 0..t_stop sampled at 0.01 second steps
dt = t[1] - t[0]

# th1 and th2 are the initial angles (degrees)
# w10 and w20 are the initial angular velocities (degrees per second)
th1 = theta1_cpp[0] * 180.0 / np.pi
w1 = 0.0
th2 = theta2_cpp[0] * 180.0 / np.pi
w2 = 0.0

# initial state
state = np.radians([th1, w1, th2, w2])

# integrate the ODE using Euler's method

# A more accurate estimate could be obtained e.g. using scipy:
#
y = scipy.integrate.solve_ivp(
    derivs, t[[0, -1]], state, t_eval=t, method="RK45", rtol=1e-12, atol=1e-12
).y.T

x1 = L1 * sin(y[:, 0])
y1 = -L1 * cos(y[:, 0])

x2 = L2 * sin(y[:, 2]) + x1
y2 = -L2 * cos(y[:, 2]) + y1

fig = plt.figure(figsize=(5, 4))
ax = fig.add_subplot(autoscale_on=False, xlim=(-L, L), ylim=(-L, 1.0))
ax.set_aspect("equal")
ax.grid()

(line,) = ax.plot([], [], "o-", lw=2, color="blue", label="matplotlib simulation")
(line_cpp,) = ax.plot([], [], "o-", lw=2, color="orange", label="cpp simulation")
ax.legend()

# trace, = ax.plot([], [], '.-', lw=1, ms=2)
time_template = "time = %.1fs"
time_text = ax.text(0.05, 0.9, "", transform=ax.transAxes)


def animate(i):
    thisx = [0, x1[i], x2[i]]
    thisy = [0, y1[i], y2[i]]

    line.set_data(thisx, thisy)
    line_cpp.set_data([0, x1_cpp[i], x2_cpp[i]], [0, y1_cpp[i], y2_cpp[i]])
    # trace.set_data(history_x, history_y)
    time_text.set_text(time_template % (i * dt))
    return line, line_cpp, time_text


mpl.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
ani = animation_pendulum.FuncAnimation(
    fig, animate, len(y), interval=dt * 1000, blit=True
)
writer = FFMpegWriter(fps=60)
ani.save("src/py/plots/video/validate_pendulum.mp4", writer=writer)

compare(x1, x2, y1, y2, x1_cpp, x2_cpp, y1_cpp, y2_cpp)
