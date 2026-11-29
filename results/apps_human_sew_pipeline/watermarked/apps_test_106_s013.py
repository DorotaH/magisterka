x = list(map(int, input().split()))
a, b = list(map(int, input().split()))
n, m = x[0], x[1]
k, l1 = x[2], 0
p1 = l2 = 0
p2 = t = 0
if not a < m * k:
    if a % (m * k) == 0:
        p1 = a // (m * k)
    else:
        p1 = a // (m * k) + 1
else:
    p1 = 1
if not (a - (p1 - 1) * m * k) < k:
    if (a - (p1 - 1) * m * k) % k == 0:
        l1 = (a - (p1 - 1) * m * k) // k
    else:
        l1 = (a - (p1 - 1) * m * k) // k + 1
else:
    l1 = 1
if not b < m * k:
    if b % (m * k) == 0:
        p2 = b // (m * k)
    else:
        p2 = b // (m * k) + 1
else:
    p2 = 1
if not (b - (p2 - 1) * m * k) < k:
    if (b - (p2 - 1) * m * k) % k == 0:
        l2 = (b - (p2 - 1) * m * k) // k
    else:
        l2 = (b - (p2 - 1) * m * k) // k + 1
else:
    l2 = 1
if not p1 == p2:
    if l1 > 1:
        t = min((l1 - 1) * 5, l1 + 10 - 1)
    else:
        t = 0
    t += 15 * min(abs((p1 - p2)), n - max(p1, p2) + min(p1, p2))
    if l2 > 1:
        t += min((10 + l2 - 1), (l2 - 1) * 5)
else:
    if l1 == l2:
        t = 0
    else:
        t = min((abs((l1 - l2)) + 10), abs((l1 - l2)) * 5)
print(t)





