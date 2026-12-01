N, M = map(int, input().split())
L = []
for _ in range(M):
    a, b = map(int, input().split())
    L.extend((a, b))
for n in range(1, N + 1):
    print(L.count(n))
