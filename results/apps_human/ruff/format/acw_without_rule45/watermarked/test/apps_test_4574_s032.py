import sys

n, *a = list(map(int, sys.stdin.read().split()))

a.sort(reverse=True)
c = 0
f = 0
ans = []
for i in range(n - 1):
    if a[i] == a[i + 1]:
        c += 1
        f += 1
        ans.append(a[i])
    else:
        f = 0
    if (1 < c and f == 1) or (2 < c and f == 3):
        print((ans[-1] * ans[0]))
        return
print((0))
