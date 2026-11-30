#include <iostream>
#include <vector>
#include <array>
using namespace std;

#define N 1'000'000L
#define M_PI 3.14159265358979323846

__global__ void pendulumKernels(float* pixels ,int width, int height, float dt, float tmax, int n){

    int x = blockIdx.x * blockDim.x + threadIdx.x;
    int y = blockIdx.y * blockDim.y + threadIdx.y;

    if(x < width && y < height){
        float theta1 = -M_PI + (2.0f * M_PI * x) / width;
        float theta2 = -M_PI + (2.0f * M_PI * y) / height;

        float w1 = 0.0f;
        float w2 = 0.0f;

        printf("(%f, %f)\n", theta1, theta2);
    }


}

int main(){
    
    const int width = 1000;
    const int height = 1000;

    float dt = 0.0001;
    float tmax = 20.0;
    int n = ceil(tmax/dt);

    float *pixels;
    float *d_pixels;

    pixels = (float*)malloc(sizeof(float)*N);

    cudaMalloc((void **)&d_pixels, N * sizeof(float));

    cudaMemcpy(d_pixels, pixels, N * sizeof(float), cudaMemcpyHostToDevice);

    dim3 block_size(32,4);
    dim3 grid_size((width + block_size.x - 1)/block_size.x, (height + block_size.y - 1) / block_size.y);

    // printf("grid size(%d, %d) and block size(%d, %d)", grid_size.x, grid_size.y, block_size.x, block_size.y);

    pendulumKernels<<<grid_size,block_size>>>(d_pixels, width, height, dt, tmax, n);
    cudaDeviceSynchronize();

    cudaMemcpy(pixels, d_pixels, N * sizeof(float), cudaMemcpyDeviceToHost);

    cout << *pixels << endl;

    cudaFree(d_pixels);
    free(pixels);

    return 0;
}