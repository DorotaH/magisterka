n, k = list(map(int, input().split()))
ai = list(map(int, input().split()))
ans = 0
for i in range(0, n):
    if k < ai[i]:
        break
    ans += 1
for i in range(n - 1, -1, -1):
    if k < ai[i]:
        break
    ans += 1
print(min(n, ans))
