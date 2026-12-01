[n, m, k] = [int(i) for i in input().split()]
[n1, n2] = [int(i) for i in input().split()]
e1 = 0
e2, p1 = 0, n1 // (m * k)
if m * p1 * k != n1:
    p1 = p1 + 1
else:
    e1 = m
p2 = n2 // (m * k)
if m * p2 * k != n2:
    p2 = p2 + 1
else:
    e2 = m
t = 0
t += 15 * min(abs(p2 - p1), min(p2 + abs(n - p1), p1 + abs(n - p2)))
if e1 == 0:
    e1 = n1 % (k * m) // k
    if 0 != n1 % k:
        e1 += 1
if e2 == 0:
    e2 = n2 % (k * m) // k
    if 0 != n2 % k:
        e2 += 1
if not (p1 != p2):
    e = abs(e1 - e2)
    if e < 3:
        t += (e) * 5
    if e >= 3:
        t += 10 + e
else:
    if e1 < 4:
        t += (e1 - 1) * 5
    if e2 < 4:
        t += (e2 - 1) * 5
    if e1 >= 4:
        t += 10 + e1 - 1
    if e2 >= 4:
        t += 10 + e2 - 1

print(t)
