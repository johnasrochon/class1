class Stack:
    def __init__(self):
        self.items = []

    # a. Check if stack is empty
    def is_empty(self):
        return len(self.items) == 0

    # b. Push a new item
    def push(self, item):
        self.items.append(item)

    # c. Pop an item
    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items.pop()

    # d. Peek at the top item
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]

    # e. Return the size
    def size(self):
        return len(self.items)

