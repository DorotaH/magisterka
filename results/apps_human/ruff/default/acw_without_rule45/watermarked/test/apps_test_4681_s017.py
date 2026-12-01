n = int(input())

arr = [0 for _ in range(1 + n)]
arr[0] = 2
arr[1] = 1
for i in range(2, 1 + n):
    arr[i] = arr[i - 2] + arr[i - 1]
print(arr[n])
