class MyNum:
    def __init__(self, n):
        self.n = n
    def __add__(self, other):
        return MyNum(self.n + other)
    def get_val(self):
        return self.n