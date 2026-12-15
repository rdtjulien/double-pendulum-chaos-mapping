import imageio_ffmpeg
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation

WIDTH = 1000
HEIGHT = 1000


# Read data from binary file
def get_flip(path):
    data = np.memmap(path, dtype=np.float32, mode="r")
    return data.reshape(HEIGHT, WIDTH)


# Create a video of flips mapping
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
    ani.save("src/py/plots/video/flip.mp4", writer=writer)
    plt.close(fig)


data = get_flip("data/flip.bin")

animation_flip(data)
