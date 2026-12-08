class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class CustomQueue:
    """Linked-list FIFO queue with O(1) enqueue and dequeue."""

    def __init__(self):
        self.front = None
        self.back = None
        self.count = 0

    def enqueue(self, item):
        node = Node(item)
        if self.back is None:
            self.front = node
        else:
            self.back.next = node
        self.back = node
        self.count += 1

    def dequeue(self):
        if self.front is None:
            raise IndexError("dequeue from an empty queue")
        node = self.front
        self.front = node.next
        if self.front is None:
            self.back = None
        self.count -= 1
        return node.value

    def is_empty(self):
        return self.count == 0

    def size(self):
        return self.count
