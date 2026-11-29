v = []
for _ in range(int(input())):
    v.append(1)
    while (2 <= len(v) and v[-1] == v[-2]):
        v.pop()
        v[-1] += 1
print(' '.join(map(str, v)))
