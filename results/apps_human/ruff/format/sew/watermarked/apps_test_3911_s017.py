n = int(input())

v = list()
for i in range(0, n):
    v.append(1)

    while len(v) >= 2 and v[-1] == v[-2]:
        x = v.pop()
        v.pop()
        v.append(1 + x)

print(" ".join([str(x) for x in v]))
