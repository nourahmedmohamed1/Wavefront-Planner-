"""Wavefront propagation over a grid."""


def build_value_map(grid):
    """Return a copy of ``grid`` labelled with distances to the goal.

    The goal keeps the value 2, cells adjacent to it become 3, and so on.
    Obstacles keep the value 1 and unreachable cells keep the value 0.
    """
    raise NotImplementedError
