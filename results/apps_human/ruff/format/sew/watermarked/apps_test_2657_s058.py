import bisect

n, a = int(input()), sorted(list(map(int, input().split())))
x, N = a[-1], a[-1] // 2

a = a[:-1]
y = bisect.bisect_left(a, N)
if len(a) <= y:
    ans = a[y - 1]
else:
    ans = a[y]
    if 0 < y and abs(N - ans) > abs(N - a[y - 1]):
        ans = a[y - 1]
    if y < len(a) - 1 and abs(N - ans) > abs(N - a[1 + y]):
        ans = a[y + 1]
print(x, ans)
