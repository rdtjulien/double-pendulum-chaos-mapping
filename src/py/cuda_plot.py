import matplotlib.pyplot as plt
import numpy as np
import polars as pl
from matplotlib import animation
from PIL import Image
from matplotlib.animation import FFMpegWriter, FuncAnimation
import imageio_ffmpeg
import matplotlib as mpl

WIDTH = 1000
HEIGHT = 1000


def get_data(path):
    data = np.memmap(path, dtype=np.float32, mode="r")

    size_frame = WIDTH * HEIGHT * 2
    num_frames = len(data) // size_frame

    frames = data[: num_frames * size_frame].reshape(num_frames, HEIGHT, WIDTH, 2)

    t1_frames = frames[:, :, :, 0]
    t2_frames = frames[:, :, :, 1]
    return t1_frames, t2_frames

def get_flip(path):
    data = np.memmap(path, dtype=np.float32, mode="r")
    return data.reshape(HEIGHT, WIDTH)


def rgb(t1, t2):
    r = 0.5 * (1 - np.sin(t1))
    g = 0.5 * (1 - np.cos(t2))
    b = 0.5 * (1 - np.cos(t1))

    return np.clip(np.dstack((r, g, b)), 0, 1)

def load_image(path):
    img = Image.open(path).convert("RGB")
    res = img.resize((WIDTH, HEIGHT))
    return np.array(np.flipud(res))


def color_image(t1, t2, img_array):
    x = ((t1 + np.pi) / (2 * np.pi)) * WIDTH % WIDTH
    y = ((t2 + np.pi) / (2 * np.pi)) * HEIGHT % HEIGHT
    return img_array[y.astype(int), x.astype(int)]

def animation_chaos(t1_frames, t2_frames):
    fps = 50

    num_frames = len(t1_frames)
    img_array = load_image("img/isc.png")

    fig, ax = plt.subplots(figsize=(10, 10))

    im = ax.imshow(
        rgb(t1_frames[0], t2_frames[0]),
        extent=[-np.pi, np.pi, -np.pi, np.pi],
        origin="lower",
        animated=True,
    )

    ax.set_title("1000x1000 pendulum chaos")
    ax.set_xlabel("t1")
    ax.set_ylabel("t2")
    ax.legend()

    def update(index_frames):
        color = color_image(t1_frames[index_frames], t2_frames[index_frames], img_array)
        im.set_array(color)
        return (im,)

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=num_frames,
        interval=1000 / fps,
        blit=True,
    )
    ani = FuncAnimation(fig, update, frames=num_frames, blit=True)
    mpl.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
    writer = FFMpegWriter(fps=fps)
    ani.save("src/py/plots/chaos.mp4", writer=writer)

def animation_flip(data):
    tmax = 30
    fps = 50
    num_frames = tmax * fps

    fig, ax = plt.subplots(figsize=(10, 10))

    im = ax.imshow(
        np.full_like(data, np.nan),
        cmap="hot",
        vmin=0,
        vmax=tmax,
        extent=[-np.pi, np.pi, -np.pi, np.pi],
        origin="lower",
        animated=True,
    )

    fig.colorbar(im, label="Time to flip")
    ax.set_title("1000x1000 pendulum flips")
    ax.set_xlabel("t1")
    ax.set_ylabel("t2")

    def update(i):
        current_time = i / fps
        frame = np.where((data >= 0) & (data <= current_time), data, np.nan)
        im.set_array(frame)
        return (im,)

    ani = FuncAnimation(fig, update, frames=num_frames, blit=True)
    mpl.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
    writer = FFMpegWriter(fps=fps)
    ani.save("src/py/plots/flip.mp4", writer=writer)
    plt.close(fig)

# t1, t2 = get_data("data/pendulum.bin")
data = get_flip("data/flip.bin")

# animation_chaos(t1, t2)
animation_flip(data)