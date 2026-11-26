#include <iostream>
#include <fstream>
#include <vector>
#include <cmath>
#include <string>
#include <array>

#include "constants.h"

using namespace constants;
using namespace std;

#define M_PI 3.14159265358979323846

void store_simulation(string path, vector<float> &x1, vector<float> &x2, vector<float> &y1, vector<float> &y2, vector<float> &t, vector<float> &th1, vector<float> &th2, vector<float> &e_pot, vector<float> &e_cin)
{
    ofstream file(path);

    if (!file.is_open())
    {
        cerr << "Failed to open" << endl;
        return;
    }

    file << "x1,y1,x2,y2,t,th1,th2,e_pot,e_cin\n";
    for (int i = 0; i < x1.size(); i++)
    {
        file << x1[i] << "," << y1[i] << "," << x2[i] << "," << y2[i] << "," << t[i] << "," << th1[i] << "," << th2[i] << "," << e_pot[i] << "," << e_cin[i] << "\n";
    }

    file.close();
}

array<float, 4> derivate(float theta1, float theta2, int m1, int m2, int l1, int l2, float g, float w1, float w2)
{

    float delta = theta1 - theta2;

    float denominator = 2.0f * m1 + m2 - m2 * cos(2.0f * delta);

    float v_w1 = (-g * (2.0f * m1 + m2) * sin(theta1) - m2 * g * sin(theta1 - 2.0f * theta2) - 2.0f * sin(delta) * m2 * (w2 * w2 * l2 + w1 * w1 * l1 * cos(delta))) / (l1 * denominator);
    float v_w2 = (2.0f * sin(delta) * (w1 * w1 * l1 * (m1 + m2) + g * (m1 + m2) * cos(theta1) + w2 * w2 * l2 * m2 * cos(delta))) / (l2 * denominator);

    return {v_w1, v_w2, w1, w2};
}

float update_rk(float dt, float k1, float k2, float k3, float k4)
{
    return dt / 6.0f * (k1 + 2.0f * k2 + 2.0f * k3 + k4);
}

array<float, 4> rk4_step(float theta1, float theta2, int m1, int m2, int l1, int l2, float g, float w1, float w2, float dt)
{
    auto [rk1_w1, rk1_w2, rk1_theta1, rk1_theta2] = derivate(theta1, theta2, m1, m2, l1, l2, g, w1, w2);
    auto [rk2_w1, rk2_w2, rk2_theta1, rk2_theta2] = derivate(theta1 + 0.5f * dt * rk1_theta1, theta2 + 0.5f * dt * rk1_theta2, m1, m2, l1, l2, g, w1 + 0.5f * dt * rk1_w1, w2 + 0.5f * dt * rk1_w2);
    auto [rk3_w1, rk3_w2, rk3_theta1, rk3_theta2] = derivate(theta1 + 0.5f * dt * rk2_theta1, theta2 + 0.5f * dt * rk2_theta2, m1, m2, l1, l2, g, w1 + 0.5f * dt * rk2_w1, w2 + 0.5f * dt * rk2_w2);
    auto [rk4_w1, rk4_w2, rk4_theta1, rk4_theta2] = derivate(theta1 + dt * rk3_theta1, theta2 + dt * rk3_theta2, m1, m2, l1, l2, g, w1 + dt * rk3_w1, w2 + dt * rk3_w2);

    theta1 += update_rk(dt, rk1_theta1, rk2_theta1, rk3_theta1, rk4_theta1);
    theta2 += update_rk(dt, rk1_theta2, rk2_theta2, rk3_theta2, rk4_theta2);
    w1 += update_rk(dt, rk1_w1, rk2_w1, rk3_w1, rk4_w1);
    w2 += update_rk(dt, rk1_w2, rk2_w2, rk3_w2, rk4_w2);

    return {theta1, theta2, w1, w2};
}

int main()
{
    float theta1 = 170 * M_PI / 180;
    float theta2 = 180 * M_PI / 180;

    float v_angular1 = 0;
    float v_angular2 = 0;

    float dt = 0.0001;
    float tmax = 20.0;
    int N = ceil(tmax / dt);

    vector<float> res1, res2, w_res1, w_res2;

    for (int i = 0; i < N; i++)
    {
        res1.push_back(theta1);
        res2.push_back(theta2);

        w_res1.push_back(v_angular1);
        w_res2.push_back(v_angular2);

        auto [theta1_o, theta2_o, w1, w2] = rk4_step(theta1, theta2, m1, m2, l1, l2, gravity, v_angular1, v_angular2, dt);

        if(theta1_o < -M_PI){
            theta1 = theta1_o + M_PI*2; 
        } else if (theta1_o > M_PI) {
            theta1 = theta1_o - M_PI*2;
        } else {
            theta1 = theta1_o;
        }

        if(theta2_o < -M_PI){
            theta2 = theta2_o + M_PI*2; 
        } else if (theta2_o > M_PI) {
            theta2 = theta2_o - M_PI*2;
        } else {
            theta2 = theta2_o;
        }

        v_angular1 = w1;
        v_angular2 = w2;
    }

    float x1, x2, y1, y2, tmp_epot, tmp_ecin;
    vector<float> v_x1, v_x2, v_y1, v_y2, v_t, v_th1, v_th2, e_pot, e_cin;

    float frames = 1.0f / 60.0f;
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