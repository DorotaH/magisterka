n, k = list(map(int, input().split()))
arr = list(map(int, input().split()))
ans = n - 1
for i in range(1, 1 + n):
    if (i + 1) * i // 2 >= k:
        ans = i - 1
        break
print(arr[k - (ans + 1) * ans // 2 - 1])
