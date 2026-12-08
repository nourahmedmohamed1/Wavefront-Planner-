"""Wavefront propagation over a grid."""

from .grid import deep_copy_map, neighbors
from .maps import find_goal
from .queue import CustomQueue


def build_value_map(grid):
    """Return a copy of ``grid`` labelled with distances to the goal.

    The goal keeps the value 2, cells adjacent to it become 3, and so on.
    Obstacles keep the value 1 and unreachable cells keep the value 0.
    """
    if not grid or not grid[0]:
        return []

    # Copy the original grid so the input map is never modified
    value_map = deep_copy_map(grid)
    goal = find_goal(value_map)
    if goal is None:
        return value_map

    queue = CustomQueue()
    queue.enqueue(goal)

    while not queue.is_empty():
        curr_row, curr_col = queue.dequeue()
        next_value = value_map[curr_row][curr_col] + 1

        for next_row, next_col in neighbors(value_map, curr_row, curr_col):
            # Only fill unvisited free space (0); leaves obstacles (1),
            # goal (2), and already-visited wave cells untouched.
            if value_map[next_row][next_col] == 0:
                value_map[next_row][next_col] = next_value
                queue.enqueue((next_row, next_col))

    return value_map
