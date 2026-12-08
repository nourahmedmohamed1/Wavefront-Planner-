from .grid import validate_start
from .propagation import build_value_map
from .trajectory import extract_trajectory


def planner(grid, start_row, start_column):
    """Compute the wavefront value map and optimal 1-based trajectory to the goal."""
    _, _, goal = validate_start(grid, start_row, start_column)
    value_map = build_value_map(grid, goal=goal)
    trajectory = extract_trajectory(value_map, start_row, start_column)
    return value_map, trajectory
