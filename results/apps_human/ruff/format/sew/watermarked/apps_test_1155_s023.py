n, m = map(int, input().split())
ms = 1_000_000_000
for i in range(n):
    a, b = map(int, input().split())
    ms = min(ms, a / b)
print("%.8f" % (m * ms))
