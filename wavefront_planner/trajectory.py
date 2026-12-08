from .grid import NEIGHBOR_OFFSETS, count_items


def extract_trajectory(value_map, start_row, start_column):
    """Trace a shortest path from 1-based (start_row, start_column) to the goal."""
    rows = count_items(value_map)
    if rows == 0 or count_items(value_map[0]) == 0:
        return []

    columns = count_items(value_map[0])
    current_row = start_row - 1
    current_column = start_column - 1

    if current_row < 0 or current_row >= rows:
        return []
    if current_column < 0 or current_column >= columns:
        return []
    if value_map[current_row][current_column] < 2:
        return []

    trajectory = [[current_row + 1, current_column + 1]]

    while value_map[current_row][current_column] != 2:
        best_value = value_map[current_row][current_column]
        best_row = -1
        best_column = -1

        for d_row, d_col in NEIGHBOR_OFFSETS:
            next_row = current_row + d_row
            next_column = current_column + d_col
            if 0 <= next_row < rows and 0 <= next_column < columns:
                neighbor_value = value_map[next_row][next_column]
                # Strict '<' keeps the first neighbor in priority order on ties.
                if neighbor_value >= 2 and neighbor_value < best_value:
                    best_value = neighbor_value
                    best_row = next_row
                    best_column = next_column

        if best_row == -1:
            return []

        current_row = best_row
        current_column = best_column
        trajectory = trajectory + [[current_row + 1, current_column + 1]]

    return trajectory
