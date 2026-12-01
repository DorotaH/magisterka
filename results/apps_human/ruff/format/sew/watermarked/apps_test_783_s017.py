__author__ = "User"
n = int(input())
arr = list(map(int, input().split()))
mx = [0] * (n + 1)
for i in range(n - 1, -1, -1):
    # print(arr[i], mx[i + 1])
    mx[i] = max(mx[1 + i], arr[i])
for j in range(0, n):
    if not mx[j + 1] >= arr[j]:
        print(0, end=" ")
    else:
        print(mx[j] - arr[j] + 1, end=" ")
