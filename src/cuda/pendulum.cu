#include <iostream>
#include <vector>
#include <array>
#include <cmath>
#include <fstream>
#include "common_includes.c"

using namespace std;

#define N 1'000'000L
#define M_PI 3.14159265358979323846

struct Update
{
    float theta1;
    float theta2;
    float w1;
    float w2;
};

struct Derivate
{
    float v_w1;
    float v_w2;
    float w1;
    float w2;
};

// Derivate the formula https://www.myphysicslab.com/pendulum/double-pendulum-en.html
__device__ Derivate derivate(float theta1, float theta2, float l1, float l2, float m1, float m2, float g, float w1, float w2)
{

    float delta = theta1 - theta2;

    float denominator = 2.0f * m1 + m2 - m2 * cosf(2.0f * delta);

    float v_w1 = (-g * (2.0f * m1 + m2) * sinf(theta1) - m2 * g * sinf(theta1 - 2.0f * theta2) - 2.0f * sinf(delta) * m2 * (w2 * w2 * l2 + w1 * w1 * l1 * cosf(delta))) / (l1 * denominator);
    float v_w2 = (2.0f * sinf(delta) * (w1 * w1 * l1 * (m1 + m2) + g * (m1 + m2) * cosf(theta1) + w2 * w2 * l2 * m2 * cosf(delta))) / (l2 * denominator);

    return {v_w1, v_w2, w1, w2};
}

// Numerical integration https://www.myphysicslab.com/explain/runge-kutta-en.html
__device__ Update rk4(Update t, float dt)
{

    float l1 = 1.0;
    float l2 = 1.0;
    float m1 = 1.0;
    float m2 = 1.0;
    float g = 9.81;

    Derivate k1 = derivate(t.theta1, t.theta2, l1, l2, m1, m2, g, t.w1, t.w2);
    Derivate k2 = derivate(t.theta1 + 0.5f * dt * k1.w1, t.theta2 + 0.5f * dt * k1.w2, l1, l2, m1, m2, g, t.w1 + 0.5f * dt * k1.v_w1, t.w2 + 0.5f * dt * k1.v_w2);
    Derivate k3 = derivate(t.theta1 + 0.5f * dt * k2.w1, t.theta2 + 0.5f * dt * k2.w2, l1, l2, m1, m2, g, t.w1 + 0.5f * dt * k2.v_w1, t.w2 + 0.5f * dt * k2.v_w2);
    Derivate k4 = derivate(t.theta1 + dt * k3.w1, t.theta2 + dt * k3.w2, l1, l2, m1, m2, g, t.w1 + dt * k3.v_w1, t.w2 + dt * k3.v_w2);

    t.theta1 += dt / 6.0f * (k1.w1 + 2.0f * k2.w1 + 2.0f * k3.w1 + k4.w1);
    t.theta2 += dt / 6.0f * (k1.w2 + 2.0f * k2.w2 + 2.0f * k3.w2 + k4.w2);
    t.w1 += dt / 6.0f * (k1.v_w1 + 2.0f * k2.v_w1 + 2.0f * k3.v_w1 + k4.v_w1);
    t.w2 += dt / 6.0f * (k1.v_w2 + 2.0f * k2.v_w2 + 2.0f * k3.v_w2 + k4.v_w2);

    return t;
}

// Kernel for angles mapping
__global__ void pendulumKernels(float *pixels, int width, int height, float dt, float tmax, int n, float fps)
{

    int x = blockIdx.x * blockDim.x + threadIdx.x;
    int y = blockIdx.y * blockDim.y + threadIdx.y;

    if (x < width && y < height)
    {

        int index = y * width + x;

        Update t;

        t.theta1 = -M_PI + (2.0f * M_PI * x) / width;
        t.theta2 = -M_PI + (2.0f * M_PI * y) / height;
        t.w1 = 0.0f;
        t.w2 = 0.0f;

        float frames = 1.0f / fps;
        int step = frames / dt;
        int n = ceil(tmax / dt);
        int frame = 0;

        for (int i = 0; i < n; i++)
        {
            t = rk4(t, dt);

            t.theta1 = remainderf(t.theta1, M_PI * 2);
            t.theta2 = remainderf(t.theta2, M_PI * 2);

            if (i % step == 0)
            {
                size_t index_frame = ((size_t)width * height * frame + index) * 2;
                pixels[index_frame] = t.theta1;
                pixels[index_frame + 1] = t.theta2;
                frame += 1;
            }
        }
    }
}

// Kernel for flip mapping
__global__ void flipKernel(float *flip, int width, int height, float dt, float tmax, int n, float fps)
{
    int x = blockIdx.x * blockDim.x + threadIdx.x;
    int y = blockIdx.y * blockDim.y + threadIdx.y;

    if (x < width && y < height)
    {

        int index = y * width + x;

        Update t;

        t.theta1 = -M_PI + (2.0f * M_PI * x) / width;
        t.theta2 = -M_PI + (2.0f * M_PI * y) / height;
        t.w1 = 0.0f;
        t.w2 = 0.0f;

        float frames = 1.0f / fps;
        int step = frames / dt;
        int n = ceil(tmax / dt);
        int frame = 0;
        float f_flip = -1;

        for (int i = 0; i < n; i++)
        {
            t = rk4(t, dt);

            if (t.theta1 < -M_PI || t.theta1 > M_PI || t.theta2 < -M_PI || t.theta2 > M_PI)
            {
                f_flip = i * dt;
                break;
            }
        }
        flip[index] = f_flip;
    }
}

// Store simulation in a binary file
__host__ void store_sim(const string &path, const float *pixels, size_t n)
{
    ofstream file(path, ios::binary);

    if (!file.is_open())
    {
        cerr << "Failed to open" << endl;
        return;
    }

    file.write((const char *)pixels, n * sizeof(float));
    file.close();
}

int main(int argc, char *argv[])
{

    const int width = 1000;
    const int height = 1000;

    float dt = 0.005;
    float tmax = 30.0;
    float fps = 50.0;
    int n = ceil(tmax / dt);

    dim3 block_size(32, 4);
    dim3 grid_size((width + block_size.x - 1) / block_size.x, (height + block_size.y - 1) / block_size.y);

    if (argc > 1 && string(argv[1]) == "flip")
    {
        float *flips;
        float *d_flips;

        float flip_size = N;
        flips = (float *)malloc(sizeof(float) * flip_size);

        CHECK_ERROR(cudaMalloc((void **)&d_flips, flip_size * sizeof(float)));
        CHECK_ERROR(cudaMemcpy(d_flips, flips, flip_size * sizeof(float), cudaMemcpyHostToDevice));

        flipKernel<<<grid_size, block_size>>>(d_flips, width, height, dt, tmax, n, fps);
        CHECK_ERROR(cudaDeviceSynchronize());
        CHECK_ERROR(cudaMemcpy(flips, d_flips, flip_size * sizeof(float), cudaMemcpyDeviceToHost));

        string s_flip = "data/flip.bin";
        store_sim(s_flip, flips, flip_size);

        cudaFree(d_flips);
        free(flips);
    }
    else
    {

        float *pixels;
        float *d_pixels;

        float v_size = N * 2 * tmax * fps;

        pixels = (float *)malloc(sizeof(float) * v_size);

        CHECK_ERROR(cudaMalloc((void **)&d_pixels, v_size * sizeof(float)));
        CHECK_ERROR(cudaMemcpy(d_pixels, pixels, v_size * sizeof(float), cudaMemcpyHostToDevice));

        MEASURE_TIME_MS((pendulumKernels<<<grid_size, block_size>>>(d_pixels, width, height, dt, tmax, n, fps));
                        CHECK_ERROR(cudaDeviceSynchronize()));

        CHECK_ERROR(cudaMemcpy(pixels, d_pixels, v_size * sizeof(float), cudaMemcpyDeviceToHost));
        string s = "data/pendulum.bin";
        store_sim(s, pixels, v_size);

        cudaFree(d_pixels);
        free(pixels);
    }

    return 0;
}