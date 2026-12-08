from wavefront_planner.queue import CustomQueue
from wavefront_planner.grid import deep_copy_map

q = CustomQueue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
print(q.dequeue())
print(q.dequeue())
print(q.size())

a = [[0, 1], [2, 0]]
b = deep_copy_map(a)
b[0][0] = 9
print(a)
print(b)