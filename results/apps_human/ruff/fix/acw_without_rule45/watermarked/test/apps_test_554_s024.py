n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
pSums = (1 + n) * [0]
pSums[0] = 0
for i in range(1, 1 + n):
    pSums[i] = a[i - 1] + pSums[i - 1]

ans = 0
for _ in range(m):
    l, r = list(map(int, input().split()))
    curSum = pSums[r] - pSums[l - 1]
    if curSum > 0:
        ans += curSum

print(ans)
