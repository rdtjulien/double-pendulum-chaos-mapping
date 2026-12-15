# double-pendulum-chaos-mapping
Simulate a 1000x1000 grid of double pendulums in parallel with CUDA.

## Description
This project simulates 1'000'000 double pendulums in a 1000x1000 grid in parallel on the GPU with CUDA. Every pendulum in the grid starts from a different pair of initial angles to show the chaos. Every double pendulum evolves independently and is integrated numerically with the method [Runge-kutta 4](https://www.myphysicslab.com/explain/runge-kutta-en.html). The result is the two angles from the pendulum mapped to a color and generated a video to show how the chaotic regions emerge over the time and there is also a video of mapping when a pendulum do flips.


## Project structure

```
src/
├── cpu/
|   └── main.cpp                # Run one double pendulum with cpu
├── cuda/
|   └── pendulum.cu             # Run 1000x1000 double pendulum
└── py/
    ├── plots/                  # Store videos, images and sounds
    ├── animation_pendulum.py   # Animation of a double pendulum
    ├── chaos_image.py          # Chaos mapping for metrics
    ├── color_map.py            # Animation chaos mapping
    ├── flips.py                # Animation flips mapping
    ├── song.py                 # Transform angles mapping to sound
    └── validate_pendulum.py    # Compare two different double pendulum
```

## Requirements
- **GPU:** NVIDIA GPU with CUDA
- **C++:** Compiler `g++`
- **Python:** Python 3.10+ with `uv`

## Setup

Python environment
```
uv sync
```

Compile CPU simulation
```
g++ src/cpu/main.cpp -o run
```

Run CPU simulation
```
# CSV file will be created and stored in data/test.csv
./run
```

Compile GPU simulation
```
nvcc src/cuda/pendulum.cu -o run
```

Run GPU simulation
```
# Run chaos mapping and a binary file will be created and stored in data/pendulum.bin
./run

# Run flip mapping and a binary file will be created and stored in data/flip.bin
./run flip
```

Generate videos, images and sounds
```
# Render single double pendulum animation
uv run src/py/animation_pendulum.py

# Render chaos and flips video
uv run src/py/color_map.py
uv run src/py/flips.py

# Sound pendulum angles
uv run src/py/song.py
```

## Results
### Chaos video
https://github.com/user-attachments/assets/08b990e9-8798-454c-8766-7acc7ddd6268


### Flips video
https://github.com/user-attachments/assets/a8feb093-517e-406d-8d9d-4deff60255d0
