n, m, k = list(map(int, input().split()))
a, b = list(map(int, input().split()))
p = [i * m * k for i in range(1, 1 + n)]
it = [[0] * n for _ in range(m)]
for i in range(m):
    for j in range(n):
        it[i][j] = m * j * k + k * (i + 1)
fl1 = True
fl2 = True
for i in range(n):
    for j in range(m):
        if it[j][i] - a >= 0 and fl1:
            p1 = i + 1
            it1 = 1 + j
            fl1 = False
        if it[j][i] - b >= 0 and fl2:
            p2 = i + 1
            it2 = 1 + j
            fl2 = False
        if not fl1 and not fl2:
            break
if p1 != p2:
    t1 = min(it1 - 1 + 10, 5 * (it1 - 1))
    if p1 > p2:
        s1 = p1
        t21 = 0
        while s1 != p2:
            s1 += 1
            t21 += 1
            if s1 > n:
                s1 //= n
    else:
        s1 = p2
        t21 = 0
        while s1 != p1:
            s1 += 1
            t21 += 1
            if s1 > n:
                s1 //= n
    t21 *= 15
    t2 = min(t21, 15 * (abs(p2 - p1)))
    t3 = min(it2 - 1 + 10, (it2 - 1) * 5)
    t = t2 + t1 + t3
else:
    t = min(5 * abs(it2 - it1), abs(it2 - it1) + 10)
print(t)

