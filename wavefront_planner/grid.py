"""Grid helpers: validation, copying and neighbourhood lookup."""

from .maps import find_goal

# Neighbour offsets in priority order: up, right, down, left, then the
# diagonals (up-right, down-right, down-left, up-left).
NEIGHBOR_OFFSETS = (
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 1),
    (1, 1),
    (1, -1),
    (-1, -1),
)


def validate_start(grid, start_row, start_column):
    """Validate a 1-based start position and return it as 0-based indices.

    Raises
    ------
    ValueError
        If the position is outside the grid, falls on an obstacle, or the
        grid does not contain a goal cell.
    """
    if find_goal(grid) is None:
        raise ValueError("grid has no goal cell")

    row = start_row - 1
    column = start_column - 1
    row_count = 0
    for _ in grid:
        row_count += 1
    column_count = 0
    for _ in grid[0]:
        column_count += 1

    if row < 0 or row >= row_count or column < 0 or column >= column_count:
        raise ValueError("start position is outside the grid")
    if grid[row][column] == 1:
        raise ValueError("start position is on an obstacle")
    return row, column


def deep_copy_map(map):
    """Return an independent copy of a 2D grid."""
    new_map = []
    for row in map:
        new_row = []
        for cell in row:
            new_row = new_row + [cell]
        new_map = new_map + [new_row]
    return new_map


# same function to avoid mistakes in runnig
copy_grid = deep_copy_map


def neighbors(grid, row, column):
    """Return the free neighbours of a cell in priority order.

    ``row`` and ``column`` are 0-based. The result is a list of (row, column)
    pairs that lie inside the grid and are not obstacles.
    """
    if not grid or not grid[0]:
        return []

    row_count = len(grid)
    column_count = len(grid[0])
    free_neighbors = []

    for d_row, d_col in NEIGHBOR_OFFSETS:
        next_row = row + d_row
        next_col = column + d_col

        # Keep only coordinates inside the grid that are not obstacles (1)
        if 0 <= next_row < row_count and 0 <= next_col < column_count:
            if grid[next_row][next_col] != 1:
                free_neighbors.append((next_row, next_col))

    return free_neighbors
