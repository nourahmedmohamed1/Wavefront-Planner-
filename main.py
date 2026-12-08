import os

from wavefront_planner import load_maze, load_small_map, planner
from wavefront_planner.grid import count_items
from wavefront_planner.visualization import plot_map


def main():
    figures_dir = "figures"
    os.makedirs(figures_dir, exist_ok=True)

    small_map = load_small_map()
    small_values, small_path = planner(small_map, 13, 2)
    print(f"Small map path length: {count_items(small_path)} cells")
    plot_map(
        small_values,
        small_path,
        save_path=os.path.join(figures_dir, "small_map.png"),
    )

    maze = load_maze()
    maze_values, maze_path = planner(maze, 45, 4)
    print(f"Large maze path length: {count_items(maze_path)} cells")
    plot_map(
        maze_values,
        maze_path,
        save_path=os.path.join(figures_dir, "large_maze.png"),
    )


if __name__ == "__main__":
    main()
