n, m = map(int, input().split())
a = list(map(int, input().split()))
ans = 0
for _ in range(m):
    l, r = map(int, input().split())
    s = sum(a[j] for j in range(l - 1, r))
    if 0 <= s:
        ans += s
print(ans)
