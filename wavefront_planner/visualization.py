"""Plotting helpers for grids and trajectories."""


def plot_map(value_map, trajectory=None, save_path=None, show=True):
    """Draw a value map and, optionally, a trajectory.

    The goal is taken from the cell whose value is 2. When a trajectory is
    given, its first point is marked as the start.

    Parameters
    ----------
    value_map : list[list[int]]
        Grid produced by the wavefront propagation.
    trajectory : list[list[int]], optional
        1-based [row, column] pairs from start to goal.
    save_path : str, optional
        When given, the figure is written to this path.
    show : bool, default True
        Whether to display the figure interactively.
    """
    raise NotImplementedError
