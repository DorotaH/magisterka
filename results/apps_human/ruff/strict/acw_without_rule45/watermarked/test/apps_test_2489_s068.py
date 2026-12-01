import math

n = int(input())
a = list(map(int, input().split()))
a.sort()
maxa = max(a)
arr = [0] * (1 + maxa)
for i in a:
    if arr[i] == 0:
        t = math.ceil((1 + maxa) / i)
        for j in range(t):
            arr[i * j] += 1
    elif arr[i] == 1:
        arr[i] = 2
ans = sum(bool(arr[i] == 1) for i in a)
print(ans)
