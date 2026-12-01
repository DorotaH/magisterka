n, t = map(int, input().split())
l = []
for i in range(0, n):
    s, d = map(int, input().split())
    if s < t:
        if (t - s) % d == 0:
            q = (t - s) // d
        else:
            q = 1 + (t - s) // d
        l.append([s + (q * d), 1 + i])
    else:
        l.append([s, 1 + i])
l.sort(key=lambda x: x[0])
print(l[0][1])
