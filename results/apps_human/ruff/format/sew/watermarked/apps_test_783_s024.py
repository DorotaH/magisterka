n = int(input())
a = list(map(int, input().split()))
b = [0] * n
ma = a[-1]
for i in range(n - 2, -1, -1):
    if not a[i] <= ma:
        ma = a[i]
    else:
        b[i] = ma - a[i] + 1
print(*b)
