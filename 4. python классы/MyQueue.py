class MyQueue:
    def __init__(self):
        self.myqueue = []

    def push(self, val):
        self.myqueue.append(val)

    def front(self):
        return self.myqueue[0]

    def pop(self):
        self.myqueue.pop(0)