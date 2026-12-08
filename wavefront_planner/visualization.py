import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from .grid import count_items
from .maps import find_goal

FREE, OBSTACLE, PATH, START, GOAL = 0, 1, 2, 3, 4
COLORS = ListedColormap(
    ["white", "lightgray", "tomato", "lightskyblue", "limegreen"]
)

# Skip cell-value text annotations on large grids where numbers overlap.
MAX_ANNOTATED_CELLS = 500


def plot_map(value_map, trajectory=None, save_path=None, show=True):
    """Plot a wavefront value map and optional 1-based trajectory."""
    rows = count_items(value_map)
    if rows == 0 or count_items(value_map[0]) == 0:
        return

    columns = count_items(value_map[0])
    goal = find_goal(value_map)

    # Color each cell by category.
    background = [
        [OBSTACLE if cell == 1 else FREE for cell in row] for row in value_map
    ]
    if trajectory:
        for row, column in trajectory:
            background[row - 1][column - 1] = PATH
        start_row, start_column = trajectory[0]
        background[start_row - 1][start_column - 1] = START
    if goal is not None:
        background[goal[0]][goal[1]] = GOAL

    figure, axes = plt.subplots(figsize=(8, 8 * rows / columns))
    axes.imshow(background, cmap=COLORS, vmin=-0.5, vmax=4.5)
    axes.set_title("Value Map with Trajectory")

    if rows * columns <= MAX_ANNOTATED_CELLS:
        axes.set_xticks([x - 0.5 for x in range(columns + 1)], minor=True)
        axes.set_yticks([y - 0.5 for y in range(rows + 1)], minor=True)
        axes.grid(which="minor", color="black", linewidth=0.5)
        axes.tick_params(which="minor", length=0)

        font_size = 10 if max(rows, columns) <= 20 else 8
        for row in range(rows):
            for column in range(columns):
                axes.text(
                    column,
                    row,
                    str(value_map[row][column]),
                    ha="center",
                    va="center",
                    fontsize=font_size,
                )
    elif trajectory:
        path_columns = [point[1] - 1 for point in trajectory]
        path_rows = [point[0] - 1 for point in trajectory]
        axes.plot(path_columns, path_rows, color="darkred", linewidth=1.5)

    axes.set_xticks([])
    axes.set_yticks([])
    figure.tight_layout()

    if save_path:
        figure.savefig(save_path, dpi=150)
    if show:
        plt.show()
    else:
        plt.close(figure)
