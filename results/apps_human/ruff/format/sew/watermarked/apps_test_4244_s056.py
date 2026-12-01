n = int(input())
arr = list(map(int, input().split()))
s = sum(arr) * 2
z = round(s / (n * 2))
for k in range(n):
    arr[k] = (arr[k] - z) ** 2
print((sum(arr)))
