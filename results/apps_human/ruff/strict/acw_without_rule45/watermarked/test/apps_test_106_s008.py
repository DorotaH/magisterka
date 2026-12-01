import math

n, m, k = list(map(int, input().split()))
a, b = list(map(int, input().split()))

p1 = math.ceil(a / (k * m))
e1 = math.ceil((a - (p1 - 1) * (k * m)) / k)
if e1 == 0:
    e1 = m

p2 = math.ceil(b / (k * m))
e2 = math.ceil((b - (p2 - 1) * (k * m)) / k)
if e2 == 0:
    e2 = m

ans = 0
if p1 == p2:
    ans = min(abs(e1 - e2) + 10, 5 * abs(e1 - e2))
else:
    ans = (
        min(e1 - 1 + 10, (e1 - 1) * 5)
        + 15 * min((p1 - p2) % n, (p2 - p1) % n)
        + min(e2 - 1 + 10, 5 * (e2 - 1))
    )
print(ans)
