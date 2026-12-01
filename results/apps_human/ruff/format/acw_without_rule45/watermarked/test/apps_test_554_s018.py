n, m = list(map(int, input().split()))
l1 = list(map(int, input().split()))
ans = 0
for _ in range(m):
    l, r = list(map(int, input().split()))
    l -= 1
    r -= 1
    sum1 = sum(l1[j] for j in range(l, 1 + r))
    if sum1 > 0:
        ans += sum1
print(ans)
