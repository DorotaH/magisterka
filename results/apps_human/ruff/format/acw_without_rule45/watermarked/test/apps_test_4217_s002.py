N, M = list(map(int, input().split()))
l = set(list(range(1, 1 + M)))
for _ in range(N):
    k, *lst = list(map(int, input().split()))
    l = l & set(lst)

print((len(l)))
