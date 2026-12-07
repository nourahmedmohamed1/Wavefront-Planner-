# Wavefront Planner

Path planning on a 2D occupancy grid using the wavefront algorithm. Distance
values are propagated outward from the goal over free cells with 8-point
connectivity, then an optimal path is traced back from a given start cell.

## Grid format

A grid is a list of rows, where each cell is one of:

| Value | Meaning  |
|-------|----------|
| 0     | free     |
| 1     | obstacle |
| 2     | goal     |

Coordinates in the public API are 1-based: `planner(grid, 13, 2)` starts at
row 13, column 2. Internally, helper functions work with 0-based indices.
The returned trajectory is a list of 1-based `[row, column]` pairs from the
start to the goal.

## Layout

```
main.py                        Demo entry point
data/maze.mat                  Large maze
wavefront_planner/
    maps.py                    Loading grids and locating the goal
    grid.py                    Validation, copying and neighbour lookup
    queue.py                   FIFO queue used by the search
    propagation.py             Wavefront distance propagation
    trajectory.py              Path extraction
    visualization.py           Plotting
    planner.py                 Public planner entry point
```

## Usage

```python
from wavefront_planner import load_maze, planner

grid = load_maze("data/maze.mat")
value_map, trajectory = planner(grid, 45, 4)
```

To run the demo and display the result:

```
python main.py
```

## Requirements

```
pip install -r requirements.txt
```

## Complexity

The wavefront fills every reachable cell once, so the propagation and the path
extraction are both O(rows x columns) in time and space.
