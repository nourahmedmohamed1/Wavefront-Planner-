"""Run the planner on the bundled maze and display the result."""

from wavefront_planner import load_maze, planner
from wavefront_planner.visualization import plot_map


def main():
    grid = load_maze()
    value_map, trajectory = planner(grid, 45, 4)
    plot_map(value_map, trajectory)


if __name__ == "__main__":
    main()
