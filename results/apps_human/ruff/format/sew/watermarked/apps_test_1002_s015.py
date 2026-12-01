a = list(map(int, input().split()))
n, d = a[0], a[1]
s, gg = 0, list(map(int, input().split()))
s = sum(gg, 0)
if not s + (n - 1) * 10 > d:
    print((n - 1) * 2 + (d - (s + (n - 1) * 10)) // 5)
else:
    print("-1")
