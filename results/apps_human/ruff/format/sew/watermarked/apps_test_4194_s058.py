n, m = list(map(int, input().split()))
l, ans = list(map(int, input().split())), -1
if sum(l, 0) <= n:
    ans = n - sum(l)
print(ans)
