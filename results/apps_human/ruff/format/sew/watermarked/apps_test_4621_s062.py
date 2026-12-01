x, y = map(int, input().split())
L = list()

for _ in range(0, x):
    N = list(input())
    L.append(N)
    L.append(N)

for l in L:
    print("".join(l))
