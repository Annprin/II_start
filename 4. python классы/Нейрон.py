class Neuron:

    def __init__(self, w, f = lambda x: x):
        self.x = None
        self.w = w
        self.f = f

    def forward(self, x):
        self.x = x
        res = 0
        for i in range(len(x)):
            res += self.w[i] * x[i]
        return self.f(res)

    def backlog(self):
        return self.x