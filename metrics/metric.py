import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def block():
    v = [2879, 2880, 2878, 2879, 2878, 2878, 2879, 2879, 2878, 2878]
    print(min(v))

    time = [104234, 26120, 6540, 3275, 2865, 2889, 2903, 2848, 2878]
    thread = [1, 4, 16, 32, 64, 128, 256, 512, 1024]

    plt.scatter(thread, time)
    plt.title("GPU time vs thread per block")
    plt.xlabel("Thread per block")
    plt.ylabel("time [ms]")
    plt.legend()
    plt.xscale("log", base=2)
    plt.savefig("metrics/plots/block.png")
    plt.close()


def cpuvsgpu():
    run = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    time_cpu = [9, 9, 9, 9, 9, 15, 9, 9, 9, 9]
    time_gpu = [4, 5, 4, 4, 4, 4, 4, 4, 5, 4]

    plt.scatter(run, time_cpu, label="CPU")
    plt.scatter(run, time_gpu, label="GPU")
    plt.title("CPU vs GPU time for one double pendulum")
    plt.xlabel("run")
    plt.ylabel("time [ms]")
    plt.legend()
    plt.savefig("metrics/plots/cpuvsgpu.png")
    plt.close()


def compare_image():
    img_not_me = np.asarray(Image.open("metrics/img/williamragnarsson.png"))
    img_me = np.asarray(Image.open("metrics/img/chaos.png"))

    img1 = cv2.imread("metrics/img/williamragnarsson.png")
    img2 = cv2.imread("metrics/img/chaos.png")

    sous = cv2.subtract(img1, img2)

    plt.figure(figsize=(14, 4))
    plt.subplot(1, 3, 1)
    plt.imshow(img_me)
    plt.title("My image after 30s")
    plt.xlabel("t1")
    plt.ylabel("t2")
    plt.legend()

    plt.subplot(1, 3, 2)
    plt.imshow(img_not_me)
    plt.title("image from ragnarsson after 30s")
    plt.xlabel("t1")
    plt.ylabel("t2")
    plt.legend()

    plt.subplot(1, 3, 3)
    plt.imshow(sous)
    plt.title("Substract of the 2 image")
    plt.xlabel("t1")
    plt.ylabel("t2")
    plt.savefig("metrics/plots/compare.png")
    plt.close()


block()
cpuvsgpu()
compare_image()
