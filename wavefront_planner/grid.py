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


def count_items(seq):
    """Return the number of items in a sequence without using len()."""
    count = 0
    for _ in seq:
        count += 1
    return count


def validate_start(grid, start_row, start_column):
    """Validate a 1-based start cell and return (row, column, goal) in 0-based indices."""
    row_count = count_items(grid)
    if row_count == 0 or count_items(grid[0]) == 0:
        raise ValueError("grid is empty")

    goal = find_goal(grid)
    if goal is None:
        raise ValueError("grid has no goal cell")

    row = start_row - 1
    column = start_column - 1
    column_count = count_items(grid[0])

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
            new_row = new_row + [int(cell)]
        new_map = new_map + [new_row]
    return new_map


def neighbors(grid, row, column):
    """Return 0-based (row, column) pairs of non-obstacle neighbors in priority order."""
    row_count = count_items(grid)
    if row_count == 0 or count_items(grid[0]) == 0:
        return []

    column_count = count_items(grid[0])
    free_neighbors = []

    for d_row, d_col in NEIGHBOR_OFFSETS:
        next_row = row + d_row
        next_col = column + d_col

        if 0 <= next_row < row_count and 0 <= next_col < column_count:
            if grid[next_row][next_col] != 1:
                free_neighbors = free_neighbors + [(next_row, next_col)]

    return free_neighbors
