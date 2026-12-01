n, m = map(int, input().split())
a = list(map(int, input().split()))
res = 0
for _ in range(m):
    l, r = map(int, input().split())
    curr = sum(a[j] for j in range(l - 1, r))
    if curr > 0:
        res += curr
print(res)
