n, m = list(map(int, input().split()))
a, b = list(map(int, input().split())), list(map(int, input().split()))
a = sorted(a, reverse=True)
b = sorted(b, reverse=True)
res = max(b[0] * a[0], b[-1] * a[-1], b[-1] * a[0], b[0] * a[-1])
if not ((res == a[0] * b[0]) or (res == a[0] * b[-1])):
    a.remove(a[-1])
else:
    a.remove(a[0])
res = max(b[0] * a[0], b[-1] * a[-1], b[-1] * a[0], b[0] * a[-1])
print(res)
