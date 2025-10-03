s = input()
count = 0
a = s.count('a')
for i, ci in enumerate(s):
    if ci != 'a':
        continue
    for j, cj in enumerate(s[i + 1:]):
        if cj != 'b':
            continue
        count += 1
print(count)