# Wavefront Planner

2D grid path planning using the wavefront algorithm with 8-point connectivity.
Distance values propagate outward from the goal over free cells, then a shortest
path is traced back from the start cell.

## Grid format

Each cell in the grid is one of:
- `0`: free space
- `1`: obstacle
- `2`: goal

Public coordinates are 1-based (`planner(grid, 13, 2)` starts at row 13, col 2).
Internal helpers use 0-based indices. The returned `trajectory` is a list of
1-based `[row, column]` pairs from the start cell to the goal cell.

## Structure

- `main.py` - runs the planner on both example maps and saves the plots
- `data/maze.mat` - large maze environment
- `wavefront_planner/maps.py` - map loaders and goal lookup
- `wavefront_planner/grid.py` - validation, grid copy, and neighbor lookup
- `wavefront_planner/queue.py` - linked-list FIFO queue built from scratch
- `wavefront_planner/propagation.py` - wavefront distance propagation
- `wavefront_planner/trajectory.py` - shortest-path extraction
- `wavefront_planner/visualization.py` - map and trajectory plotting
- `wavefront_planner/planner.py` - main `planner(grid, start_row, start_column)` function

## Usage

Install dependencies:

```
pip install -r requirements.txt
```

Run both example maps:

```
python main.py
```

Or import the planner directly:

```python
from wavefront_planner import load_maze, planner

grid = load_maze("data/maze.mat")
value_map, trajectory = planner(grid, 45, 4)
```

## Complexity

Each reachable cell is visited once and checks at most 8 neighbors, so
propagation takes O(rows * columns) time and space. Path extraction takes
O(path length), which is at most O(rows * columns).
