def almost_double_factorial(n):
    pr = 1
    for i in range(1, n + 1, 2):
        pr *= i
    return pr