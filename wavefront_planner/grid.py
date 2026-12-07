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


def copy_grid(grid):
    """Return an independent copy of a 2D grid."""
    raise NotImplementedError


def neighbors(grid, row, column):
    """Return the free neighbours of a cell in priority order.

    ``row`` and ``column`` are 0-based. The result is a list of (row, column)
    pairs that lie inside the grid and are not obstacles.
    """
    raise NotImplementedError
