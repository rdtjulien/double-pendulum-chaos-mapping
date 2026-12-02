import matplotlib.pyplot as plt
import numpy as np
import polars as pl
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


t1, t2 = get_data("data/prout.csv")
plot_chaos(t1, t2)
