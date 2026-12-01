n = int(input())
arr = list(map(int, input().split()))
ans = 0
for i in range(n - 1):
    if arr[i] == 1 + i:
        ans = ans + 1
        arr[1 + i], arr[i] = arr[i], arr[1 + i]
if arr[n - 1] == n:
    ans += 1
print(ans)
