k = int(input())
t, a, b, m, n, o, d, e, s, x, y, z, l = [0] * 13
for _ in range(k):
    c = input().split(" ")
    f = int(c[0])
    if c[1] == "G":
        if 1 > o:
            z = f
        if t:
            if m > 0:
                d = max(d, f - m)
            if 0 < n:
                e = max(e, f - n)
            s += min(2 * (f - o), (f - o) * 3 - d - e)
        d, e, a, b = [0] * 4
        m = f
        n = f
        o = f
        t = 1
        l += 1
    if c[1] == "R":
        a += 1
        if 1 > m:
            x = f
        if m > 0 and t:
            d = max(d, f - m)
        m = f
    if c[1] == "B":
        b += 1
        if 1 > n:
            y = f
        if 0 < n and t:
            e = max(e, f - n)
        n = f
if l > 0:
    if a > 0:
        s += m - o
    if 0 < b:
        s += n - o
    if 0 < x:
        s += z - x
    if y > 0:
        s += z - y
else:
    s = m - x + n - y
print(s)
