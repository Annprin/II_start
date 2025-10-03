s = input()
a, b, c = int(s.split()[0]), int(s.split()[1]), int(s.split()[2])
if a+b == c:
    print(True)
else:
    print(False)