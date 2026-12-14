import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def block():
    v = [2879, 2880, 2878, 2879, 2878, 2878, 2879, 2879, 2878, 2878]
    print(min(v))

    time = [104.23, 26.12, 6.54, 3.28, 2.87, 2.89, 2.90, 2.85, 2.88]
    thread = [1, 4, 16, 32, 64, 128, 256, 512, 1024]

    plt.scatter(thread, time)
    plt.title("GPU time vs thread per block")
    plt.xlabel("Thread per block")
    plt.ylabel("time [s]")
    plt.legend()
    plt.xscale("log", base=2)
    plt.yscale("log", base=2)
    plt.savefig("metrics/plots/block.png")
    plt.close()


def cpuvsgpu():
    run = [1,10,100,1000,10000,100000,1000000]
    time_cpu = [0.008, 0.082, 0.474, 3.755, 35.599]
    time_gpu = [0.018, 0.018, 0.024, 0.045, 0.280, 2.152, 18.742]

    plt.plot(run[:len(time_cpu)], time_cpu, label="CPU")
    plt.plot(run, time_gpu, label="GPU")
    plt.title("CPU sequential vs GPU parallel time")
    plt.xlabel("N pendulum")
    plt.ylabel("time [s]")
    plt.xscale("log", base=10)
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
