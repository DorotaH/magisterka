x, y = map(int, input().split())
L = []

for _ in range(x):
    N = list(input())
    L.extend((N, N))
for l in L:
    print("".join(l))
