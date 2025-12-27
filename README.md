# Transmission-Line Pathfinder — Prototype (Dijkstra Visualizer)

A prototype visualization that uses Dijkstra's algorithm to find a minimum-cost path across a 2D cost grid. Designed as an early-stage tool to evaluate route selection strategies for building electric transmission lines across large fields.

## Why this prototype exists
- Model terrain and land attributes as a grid of costs.
- Rapidly explore how path-finding behaves with realistic (continuous) terrain costs.
- Provide a visual, interactive way to inspect explored nodes, frontier and final path.

## Key files
- `Dijkstra_ways_ui.py` — main prototype. Generates a continuous cost grid and runs a visual Dijkstra algorithm using pygame.

## Dependencies
- Python 3.8+
- numpy
- scipy
- pygame

Install:
```
pip install numpy scipy pygame
```

## How it models the problem
- The grid values represent the relative "cost" of routing through a cell (1 = low cost, 9 = high cost).
- The included `generate_continuous_grid(rows, cols, scale, smooth)` uses random noise + Gaussian smoothing to create realistic, continuous terrain-like cost fields.
- Dijkstra treats each cell as a node with movement allowed on four neighbors (up/down/left/right). The cost to travel adds the destination cell's cost.

Running the prototype
```
python Dijkstra_ways_ui.py
```
- The program opens a pygame window displaying the grid:
  - Base tile color reflects cost intensity (darker = lower cost).
  - Overlays show visited nodes (explored), frontier (nodes in the priority queue), and final path (green).
  - Start (top-left) and end (bottom-right) are highlighted.
- Execution time of the algorithm is printed to the console.

## Configurable parameters (in `Dijkstra_ways_ui.py`)
- Grid generation: `generate_continuous_grid(rows, cols, scale, smooth)`:
  - `rows, cols` — grid dimensions.
  - `scale` — larger values increase range of base values before normalization.
  - `smooth` — Gaussian sigma; higher values create smoother transitions.
- Visualization: `WINDOW_SIZE`, `FPS`, color map and tile sizing.

## Limitations & next steps (for production use)
- Dijkstra is memory- and time-heavy for very large grids — consider A*, multi-resolution search, or graph contraction methods.
- Costs are a simple scalar. Real transmission planning needs multi-criteria costs: slope, land ownership, environmental constraints, construction cost, right-of-way, and regulatory constraints.
- Add capability to:
  - import/export routes (CSV, GeoJSON),
  - set arbitrary start/end points interactively,
  - add blocked cells / land-use masks,
  - run headless for batch experiments,
  - parallelize or use C/C++ backend for performance,
  - integrate with GIS data (DEM, land cover, roads).
- Add automated tests and CI for reproducible experiments.

## Contributing
- This is an early prototype. Contributions that:
  - improve performance,
  - add configurable cost models,
  - integrate real-world GIS inputs,
  - or add a CLI/headless mode
  are welcome.

## Credits
Project built by Piero Olivas.
