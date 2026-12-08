from .maps import find_goal

# Neighbor offsets in priority order:
# up, right, down, left, then up-right, down-right, down-left, up-left.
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
    """Validate a 1-based start cell and return (row, column, goal) in 0-based indices."""
    if len(grid) == 0 or len(grid[0]) == 0:
        raise ValueError("grid is empty")

    goal = find_goal(grid)
    if goal is None:
        raise ValueError("grid has no goal cell")

    row = start_row - 1
    column = start_column - 1
    row_count = len(grid)
    column_count = len(grid[0])

    if row < 0 or row >= row_count or column < 0 or column >= column_count:
        raise ValueError("start position is outside the grid")
    if grid[row][column] == 1:
        raise ValueError("start position is on an obstacle")

    return row, column, goal


def deep_copy_map(grid):
    """Return a fresh Python list-of-lists copy of a 2D grid with int values."""
    new_map = []
    for row in grid:
        new_row = []
        for cell in row:
            new_row.append(int(cell))
        new_map.append(new_row)
    return new_map


def neighbors(grid, row, column):
    """Return 0-based (row, column) pairs of non-obstacle neighbors in priority order."""
    if len(grid) == 0 or len(grid[0]) == 0:
        return []

    row_count = len(grid)
    column_count = len(grid[0])
    free_neighbors = []

    for d_row, d_col in NEIGHBOR_OFFSETS:
        next_row = row + d_row
        next_col = column + d_col

        if 0 <= next_row < row_count and 0 <= next_col < column_count:
            if grid[next_row][next_col] != 1:
                free_neighbors.append((next_row, next_col))

    return free_neighbors
