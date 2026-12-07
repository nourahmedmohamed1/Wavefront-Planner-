"""A minimal first-in, first-out queue."""


class Queue:
    """FIFO queue backed by a Python list."""

    def __init__(self):
        raise NotImplementedError

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        raise NotImplementedError

    def dequeue(self):
        """Remove and return the item at the front of the queue."""
        raise NotImplementedError

    def is_empty(self):
        """Return True when the queue holds no items."""
        raise NotImplementedError

    def size(self):
        """Return the number of items in the queue."""
        raise NotImplementedError
