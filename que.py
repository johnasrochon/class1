class Queue:
    def __init__(self):
        self.items = []

    # a. Check if queue is empty
    def is_empty(self):
        return len(self.items) == 0

    # b. Enqueue (add to back)
    def enqueue(self, item):
        self.items.append(item)

    # c. Dequeue (remove from front)
    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        return self.items.pop(0)

    # d. Return the size
    def size(self):
        return len(self.items)
