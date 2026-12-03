import matplotlib.pyplot as plt
import numpy as np
import polars as pl
from matplotlib import animation
from PIL import Image


def get_data(path):
    df = pl.read_csv(path)

    t1 = df["t1"].to_numpy()
    t2 = df["t2"].to_numpy()

    return t1, t2


def resize_image(path):
    img = Image.open(path)
    res = img.resize((1000, 1000))
    return res


def plot_chaos(t1, t2):
    width = 1000
    height = 1000

    v_t1 = t1.reshape(height, width)
    v_t2 = t2.reshape(height, width)

    r = 0.5 * (1 - np.sin(v_t1))
    g = 0.5 * (1 - np.cos(v_t2))
    b = np.zeros_like(v_t1)

    rgb = np.clip(np.dstack((r, g, b)), 0, 1)

    plt.imshow(
        rgb,
        extent=[-np.pi, np.pi, -np.pi, np.pi],
        origin="lower",
    )
    plt.savefig("src/py/plots/chaos.png")
    # plt.show()


def rgb(t1, t2):
    r = 0.5 * (1 - np.sin(t1))
    g = 0.5 * (1 - np.cos(t2))
    b = 0.5 * (1 - np.cos(t1))

    return np.clip(np.dstack((r, g, b)), 0, 1)


def animation_chaos(t1, t2):
    width = 1000
    height = 1000
    fps = 10

    size_frames = 1_000_000

    num_frames = len(t1) // size_frames
    t1_frames = t1[: num_frames * size_frames].reshape(num_frames, height, width)
    t2_frames = t2[: num_frames * size_frames].reshape(num_frames, height, width)

    fig, ax = plt.subplots(figsize=(10, 10))

    im = ax.imshow(
        rgb(t1_frames[0], t2_frames[0]),
        extent=[-np.pi, np.pi, -np.pi, np.pi],
        origin="lower",
        animated=True,
    )

    def update(index_frames):
        color = rgb(t1_frames[index_frames], t2_frames[index_frames])
        im.set_array(color)
        return (im,)

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=num_frames,
        interval=1000 / fps,
        blit=True,
    )
    writer = animation.PillowWriter(fps=50, bitrate=1800)
    ani.save("src/py/plots/choas.gif", writer=writer)


t1, t2 = get_data("data/prout.csv")
# plot_chaos(t1, t2)
animation_chaos(t1, t2)
