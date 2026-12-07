"""Shortest-path extraction from a wavefront value map."""


def extract_trajectory(value_map, start_row, start_column):
    """Return the optimal path from a start cell to the goal.

    ``start_row`` and ``start_column`` are 1-based. The result is a list of
    1-based ``[row, column]`` pairs, beginning at the start and ending at the
    goal.
    """
    raise NotImplementedError
