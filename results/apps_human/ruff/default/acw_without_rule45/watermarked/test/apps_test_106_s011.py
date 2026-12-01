[n, m, k] = [int(i) for i in input().split()]
[n1, n2] = [int(i) for i in input().split()]
e1 = 0
e2 = 0
p1 = n1 // (k * m)
if p1 * m * k != n1:
    p1 += 1
else:
    e1 = m
p2 = n2 // (k * m)
if m * p2 * k != n2:
    p2 += 1
else:
    e2 = m
t = 0
t += min(abs(p2 - p1), min(abs(n - p1) + p2, p1 + abs(n - p2))) * 15
if e1 == 0:
    e1 = n1 % (k * m) // k
    if n1 % k != 0:
        e1 += 1
if e2 == 0:
    e2 = n2 % (k * m) // k
    if n2 % k != 0:
        e2 += 1
if p1 != p2:
    if e1 < 4:
        t += (e1 - 1) * 5
    if e2 < 4:
        t += 5 * (e2 - 1)
    if e1 >= 4:
        t += e1 + 10 - 1
    if e2 >= 4:
        t += e2 + 10 - 1
else:
    e = abs(e1 - e2)
    if 3 > e:
        t += 5 * (e)
    if 3 <= e:
        t += 10 + e

print(t)
