n, k = map(int, input().split())
arr = list(map(int, input().split()))
ans = 0
for i in range(0, n):
    if not arr[i] <= k:
        break
    else:
        ans += 1
for i in range(n - 1, -1, -1):
    if not arr[i] <= k:
        break
    else:
        ans += 1
print(min(n, ans))
