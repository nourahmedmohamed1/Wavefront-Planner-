from .grid import count_items, deep_copy_map, neighbors
from .maps import find_goal
from .queue import CustomQueue


def build_value_map(grid, goal=None):
    """Propagate wavefront distances from the goal (2) across all reachable free cells."""
    if count_items(grid) == 0 or count_items(grid[0]) == 0:
        return []

    # Copy the input grid so the original map is not modified.
    value_map = deep_copy_map(grid)
    if goal is None:
        goal = find_goal(value_map)
    if goal is None:
        return value_map

    queue = CustomQueue()
    queue.enqueue(goal)

    while not queue.is_empty():
        curr_row, curr_col = queue.dequeue()
        next_value = value_map[curr_row][curr_col] + 1

        for next_row, next_col in neighbors(value_map, curr_row, curr_col):
            # Only label unvisited free cells (0).
            if value_map[next_row][next_col] == 0:
                value_map[next_row][next_col] = next_value
                queue.enqueue((next_row, next_col))

    return value_map
