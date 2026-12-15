import numpy as np
import polars as pl
from scipy.io.wavfile import write


# Read data from csv
def get_data(path):

    df = pl.read_csv(path)

    theta1 = df["th1"].to_list()
    theta2 = df["th2"].to_list()

    return theta1, theta2


# Transform angles from [-pi, pi] to [200, 5000] hz and resample
def transform_angles(theta1, theta2):

    time = 10
    samplerate = 44100
    frequency = np.interp(theta1, [-np.pi, np.pi], [200, 5000]) + np.interp(
        theta2, [-np.pi, np.pi], [200, 5000]
    )

    n_samples = int(time * samplerate)
    frequency_resample = np.interp(
        np.linspace(-1, 1, n_samples), np.linspace(-1, 1, len(frequency)), frequency
    )

    sound = np.cumsum(frequency_resample) / samplerate
    return np.sin(sound)


# Create and save audio
def play_sound(sound):
    audio = (sound * 0.1).astype(np.float32)

    write("src/py/plots/sound/normal.wav", 44100, audio)


theta1, theta2 = get_data("data/test.csv")
sound = transform_angles(theta1, theta2)
play_sound(sound)
