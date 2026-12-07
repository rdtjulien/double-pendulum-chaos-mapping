import matplotlib.pyplot as plt

v = [2879, 2880, 2878, 2879, 2878, 2878, 2879, 2879, 2878, 2878]
print(min(v))

time = [104234, 26120, 6540, 3275, 2865, 2889, 2903, 2848, 2878]
thread = [1,4,16,32,64,128,256,512,1024]

plt.scatter(thread, time)
plt.title("GPU time vs thread per block")
plt.xlabel("Thread per block")
plt.ylabel("time [ms]")
plt.legend()
plt.xscale("log", base=2)
plt.savefig("metrics/plot.png")