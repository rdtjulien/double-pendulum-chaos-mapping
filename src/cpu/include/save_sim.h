#pragma once

using namespace std;

// Save simulation in a csv file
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
