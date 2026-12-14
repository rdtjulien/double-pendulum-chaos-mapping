# double-pendulum-chaos-mapping
Simulate a 1000x1000 grid of double pendulums in parallel with CUDA.

## Description
This project simulates 1'000'000 double pendulums in a 1000x1000 grid in parallel on the GPU with CUDA. Every pendulum in the grid starts from a different pair of initial angles to show the chaos.

## Requirements
- **GPU** NVIDIA GPU with CUDA
- **C++** `g++`
- **Python** Python 3.10+ with `uv`

## Setup

Python environement
```
uv sync
```

Compile CPU simulation
```
g++ src/cpu/main.cpp -o run
```

Run CPU simulation
```
./run
```

Compile GPU simulation
```
nvcc src/cuda/pendulum.cu -o run
```

Run GPU simulation
```
# Run chaos mapping
./run

# Run flip mapping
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
