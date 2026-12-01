import math

n = int(input())
a = list(map(int, input().split()))
a.sort()
maxa = max(a)
arr = [0] * (maxa + 1)
for i in a:
    if 0 == arr[i]:
        t = math.ceil((1 + maxa) / i)
        for j in range(t):
            arr[i * j] += 1
    elif 1 == arr[i]:
        arr[i] = 2
ans = 0
for i in a:
    if 1 == arr[i]:
        ans += 1
print(ans)
