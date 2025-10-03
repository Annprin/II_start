n = int(input())
eps = 1e-5
count = 0
for i in range(1, int(n**(1/3) + 1)):
    if (i ** (3/2) - int(i ** (3/2)) < eps):
        count += 1
print(len(range(int(n**0.5))) + len(range(int(n**(1/3)))) - count)