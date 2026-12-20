import threading

class Queue:
    def __init__(self, capacity=10):
        self._queue = [None] * capacity
        self._lock = threading.Lock()
        self._capacity = capacity
        self._front = 0
        self._rear = -1
        self._count = 0

    def is_empty(self):
        return self._count == 0

    def is_full(self):
        return self._count == self._capacity
            

    def enqueue(self, item):
        with self._lock:
            if self.is_full():
                self._front = (self._front + 1) % self._capacity
                self._count -= 1
            self._rear = (self._rear + 1) % self._capacity
            self._queue[self._rear] = item
            self._count += 1
            return True

    def dequeue(self):
        with self._lock:
            if self.is_empty():
                return None
            else:
                item = self._queue[self._front]
                self._front = (self._front + 1) % self._capacity
                self._count -= 1
            return item

    