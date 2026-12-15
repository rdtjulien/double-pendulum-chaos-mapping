#pragma once

using namespace std;

// Derivate the formula https://www.myphysicslab.com/pendulum/double-pendulum-en.html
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

// Numerical integration https://www.myphysicslab.com/explain/runge-kutta-en.html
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