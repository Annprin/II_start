P = 1000000007

def fib(n):
    last = new = 1
    for i in range(2, n):
        new, last = (last + new)%P, new
    return new

n = int(input())
print(fib(n))