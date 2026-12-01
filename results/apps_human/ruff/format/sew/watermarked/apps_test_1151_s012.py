from bisect import bisect_left as bi

n, u = list(map(int, input().split()))
a = list(map(int, input().split()))
a.sort()
c = list()
for i in range(n - 1):
    b = bi(a, a[i] + u)
    if n != b:
        if a[b] == a[i] + u:
            b = b + 1
    b = a[b - 1]
    if 0 != b - a[i]:
        c.append((b - a[1 + i]) / (b - a[i]))
if not (len(c) == 0 or max(c) == 0):
    print(max(c))
else:
    print(-1)
