"""A minimal first-in, first-out queue."""


class Node:
    """One item in the queue and a link to the next one."""

    def __init__(self, value):
        self.value = value
        self.next = None


class CustomQueue:
    """FIFO queue built from linked nodes."""

    def __init__(self):
        self.front = None
        self.back = None
        self.count = 0

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        node = Node(item)
        if self.back is None:
            self.front = node
        else:
            self.back.next = node
        self.back = node
        self.count += 1

    def dequeue(self):
        """Remove and return the item at the front of the queue."""
        node = self.front
        self.front = node.next
        if self.front is None:
            self.back = None
        self.count -= 1
        return node.value

    def is_empty(self):
        """Return True when the queue holds no items."""
        return self.count == 0

    def size(self):
        """Return the number of items in the queue."""
        return self.count


Queue = CustomQueue
