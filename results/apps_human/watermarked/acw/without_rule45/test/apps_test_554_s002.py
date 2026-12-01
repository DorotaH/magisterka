n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = 0
for _ in range(m):
    left, right = list(map(int, input().split()))
    sm = sum(a[i] for i in range(left - 1, right))
    if (0 < sm):
        ans += sm
print(ans)
