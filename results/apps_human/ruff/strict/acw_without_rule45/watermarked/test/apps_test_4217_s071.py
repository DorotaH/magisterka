n, m = map(int, input().split())
L = list(range(1, 1 + m))
for _ in range(n):
    l = list(map(int, input().split()))
    del l[0]
    L = set(l) & set(L)
print(len(L))
