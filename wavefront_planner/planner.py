"""Public entry point for the wavefront planner."""


def planner(grid, start_row, start_column):
    """Compute a wavefront value map and the optimal trajectory to the goal.

    Parameters
    ----------
    grid : list[list[int]]
        Occupancy grid with 0 for free cells, 1 for obstacles and 2 for the
        goal.
    start_row, start_column : int
        1-based coordinates of the start cell.

    Returns
    -------
    value_map : list[list[int]]
        Grid of distances to the goal in wavefront form.
    trajectory : list[list[int]]
        1-based [row, column] pairs from the start to the goal.
    """
    raise NotImplementedError
