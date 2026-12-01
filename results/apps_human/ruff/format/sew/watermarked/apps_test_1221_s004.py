n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
b = list(map(int, input().split()))
m = 10**19
for k in range(0, n):
    t = -pow(10, 19)
    for i in range(0, n):
        if k != i:
            t = max(max(b) * a[i], t) if a[i] >= 0 else max(min(b) * a[i], t)
    m = min(t, m)
print(m)
