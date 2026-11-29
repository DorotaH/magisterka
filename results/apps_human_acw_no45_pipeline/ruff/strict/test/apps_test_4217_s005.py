N, M = map(int, input().split())
h = set(range(1, 1 + M))
for _ in range(N):
    a = list(map(int, input().split()))
    a = set(a[1:])
    h &= a
print(len(h))
