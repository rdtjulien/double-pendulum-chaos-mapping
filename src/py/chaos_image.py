import matplotlib.pyplot as plt
import numpy as np

WIDTH = 1000
HEIGHT = 1000


# Read data from binary file
def get_data(path):
    data = np.memmap(path, dtype=np.float32, mode="r")

    size_frame = WIDTH * HEIGHT * 2
    num_frames = len(data) // size_frame

    frames = data[: num_frames * size_frame].reshape(num_frames, HEIGHT, WIDTH, 2)

    t1_frames = frames[:, :, :, 0]
    t2_frames = frames[:, :, :, 1]
    return t1_frames, t2_frames


# The color is from https://github.com/william-ragnarsson/pendulums/blob/main/src/rendering/phaseMap/shaders/palette.wgsl
def acid(t):
    r = 0.5 * (1 - np.cos(t))
    g = 0.5 * (1 + np.cos(2 * t))
    b = 0.5 * (1 + np.cos(t))

    return np.clip(np.dstack((r, g, b)), 0, 1)


# Plot chaos angles images
def plot_chaos(t2):
    plt.imshow(
        acid(t2),
        extent=[-np.pi, np.pi, -np.pi, np.pi],
        origin="lower",
    )
    plt.imsave("src/py/plots/img/chaos.png", acid(t2), origin="lower")


t1, t2 = get_data("data/pendulum.bin")

plot_chaos(t2[-1])
