"""A minimal first-in, first-out queue."""


class CustomQueue:
    """FIFO queue backed by a Python list."""

    def __init__(self):
        self.items = []
        self.head = 0
        self.count = 0

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self.items.append(item)
        self.count += 1

    def dequeue(self):
        """Remove and return the item at the front of the queue."""
        item = self.items[self.head]
        self.head += 1
        self.count -= 1
        return item

    def is_empty(self):
        """Return True when the queue holds no items."""
        return self.count == 0

    def size(self):
        """Return the number of items in the queue."""
        return self.count

Queue = CustomQueue