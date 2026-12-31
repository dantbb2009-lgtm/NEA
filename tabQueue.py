

class Queue:
    def __init__(self):
        self.queue = [] 
        self.front = 0
        self.rear = -1
        self.count = 0

    def is_empty(self):
        return self.count == 0
         
    def enqueue(self, item):
        self.rear += 1
        self.queue.append(item)
        self.count += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        else:
            item = self.queue[self.front]
            self.front += 1
            self.count -= 1
        return item

    def peek_rear(self):
        if self.is_empty():
            return None
        else:
            return self.queue[self.rear]
