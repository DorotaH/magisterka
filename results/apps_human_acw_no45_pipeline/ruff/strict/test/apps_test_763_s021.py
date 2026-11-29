n = int(input())
a = list(map(int, input().split()))
m = float("inf")
for x in range(n):
    e = sum(a[f] * (abs(x - f) + f + x) * 2 for f in range(n))
    m = min(e, m)
print(m)
