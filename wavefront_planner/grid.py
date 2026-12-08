"""Grid helpers: validation, copying and neighbourhood lookup."""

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
    raise NotImplementedError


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
    raise NotImplementedError
