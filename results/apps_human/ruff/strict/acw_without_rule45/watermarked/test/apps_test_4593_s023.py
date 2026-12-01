x = int(input())
expotential = [0] * (1 + x)
expotential[1] = 1
for b in range(2, 1 + x):
    t = b * b
    while t <= x:
        expotential[t] = 1
        t *= b
for i in range(x, 0, -1):
    if expotential[i]:
        print(i)
        break
