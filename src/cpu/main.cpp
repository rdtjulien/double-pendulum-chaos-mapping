#include <iostream>
#include <fstream>
#include <vector>
#include <cmath>
#include <string>
#include <array>
#include <chrono>

#include "include/constants.h"
#include "include/rk4.h"
#include "include/save_sim.h"

using namespace constants;
using namespace std;
using namespace std::chrono;

#define M_PI 3.14159265358979323846

int main()
{
    float theta1 = 170 * M_PI / 180;
    float theta2 = 180 * M_PI / 180;

    float v_angular1 = 0;
    float v_angular2 = 0;

    float dt = 0.005;
    float tmax = 30.0;
    int N = ceil(tmax / dt);

    vector<float> res1, res2, w_res1, w_res2;

    // Compute simulation
    auto start = high_resolution_clock::now();
    for (int i = 0; i < N; i++)
    {
        res1.push_back(theta1);
        res2.push_back(theta2);

        w_res1.push_back(v_angular1);
        w_res2.push_back(v_angular2);

        auto [theta1_o, theta2_o, w1, w2] = rk4_step(theta1, theta2, m1, m2, l1, l2, gravity, v_angular1, v_angular2, dt);

        theta1 = remainder(theta1_o, M_PI * 2);
        theta2 = remainder(theta2_o, M_PI * 2);

        v_angular1 = w1;
        v_angular2 = w2;
    }
    auto stop = high_resolution_clock::now();
    auto duration = duration_cast<milliseconds>(stop - start);
    cout << duration.count() << endl;

    float x1, x2, y1, y2, tmp_epot, tmp_ecin;
    vector<float> v_x1, v_x2, v_y1, v_y2, v_t, v_th1, v_th2, e_pot, e_cin;

    // Store 50 frames per seconds
    float frames = 1.0f / 50.0f;
    int step = frames / dt;
    for (int i = 0; i < N; i += step)
    {
        x1 = l1 * sin(res1[i]);
        y1 = -l1 * cos(res1[i]);

        x2 = x1 + l2 * sin(res2[i]);
        y2 = y1 - l2 * cos(res2[i]);

        tmp_epot = m1 * gravity * (y1 + l1) + m2 * gravity * (y2 + l1 + l2);
        tmp_ecin = 0.5f * m1 * (w_res1[i] * l1) * (w_res1[i] * l1) + 0.5f * m2 * ((w_res1[i] * l1) * (w_res1[i] * l1) + (w_res2[i] * l2) * (w_res2[i] * l2) + 2.0f * w_res1[i] * w_res2[i] * l1 * l2 * cos(res1[i] - res2[i]));

        v_x1.push_back(x1);
        v_x2.push_back(x2);
        v_y1.push_back(y1);
        v_y2.push_back(y2);

        v_t.push_back(i * dt);

        v_th1.push_back(res1[i]);
        v_th2.push_back(res2[i]);

        e_pot.push_back(tmp_epot);
        e_cin.push_back(tmp_ecin);
    }

    store_simulation(path, v_x1, v_x2, v_y1, v_y2, v_t, v_th1, v_th2, e_pot, e_cin);

    return 0;
}