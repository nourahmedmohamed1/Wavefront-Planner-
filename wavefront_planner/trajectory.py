"""Shortest-path extraction from a wavefront value map."""

from .grid import NEIGHBOR_OFFSETS


def extract_trajectory(value_map, start_row, start_column):
    """Return the optimal path from a start cell to the goal.

    ``start_row`` and ``start_column`` are 1-based. The result is a list of
    1-based ``[row, column]`` pairs, beginning at the start and ending at the
    goal.
    """
    # Count rows and columns manually (no built-in len())
    rows = 0
    for _ in value_map:
        rows += 1
    if rows == 0:
        return []

    cols = 0
    for _ in value_map[0]:
        cols += 1

    # Convert 1-based coordinates to 0-based indices
    r = start_row - 1
    c = start_column - 1

    # Invalid start: out of bounds, obstacle (1), or unreachable (0)
    if r < 0 or r >= rows or c < 0 or c >= cols:
        return []
    if value_map[r][c] < 2:
        return []

    trajectory = [[r + 1, c + 1]]

    while value_map[r][c] != 2:
        best_value = value_map[r][c]
        best_r = -1
        best_c = -1

        for dr, dc in NEIGHBOR_OFFSETS:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                v = value_map[nr][nc]
                # Strict "<" preserves priority order on equal values
                if v >= 2 and v < best_value:
                    best_value = v
                    best_r = nr
                    best_c = nc

        if best_r == -1:
            return []

        r = best_r
        c = best_c
        trajectory.append([r + 1, c + 1])

    return trajectory
