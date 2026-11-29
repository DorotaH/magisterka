x = list(map(int, input().split()))
a, b = list(map(int, input().split()))
n = x[0]
m = x[1]
k = x[2]
l1 = 0
p1 = 0
l2 = 0
p2 = 0
t = 0
if a < k * m:
    p1 = 1
else:
    p1 = a // (k * m) if a % (k * m) == 0 else a // (k * m) + 1
if (a - m * (p1 - 1) * k) < k:
    l1 = 1
else:
    if (a - m * (p1 - 1) * k) % k == 0:
        l1 = (a - m * (p1 - 1) * k) // k
    else:
        l1 = (a - m * (p1 - 1) * k) // k + 1
if b < k * m:
    p2 = 1
else:
    p2 = b // (k * m) if b % (k * m) == 0 else b // (k * m) + 1
if (b - m * (p2 - 1) * k) < k:
    l2 = 1
else:
    if (b - m * (p2 - 1) * k) % k == 0:
        l2 = (b - m * (p2 - 1) * k) // k
    else:
        l2 = (b - m * (p2 - 1) * k) // k + 1
if p1 == p2:
    if l1 == l2:
        t = 0
    else:
        t = min((abs((l1 - l2)) + 10), 5 * abs((l1 - l2)))
else:
    if 1 < l1:
        t = min(5 * (l1 - 1), 10 + l1 - 1)
    else:
        t = 0
    t += 15 * min(abs((p1 - p2)), n - max(p1, p2) + min(p1, p2))
    if l2 > 1:
        t += min((l2 + 10 - 1), (l2 - 1) * 5)
print(t)





