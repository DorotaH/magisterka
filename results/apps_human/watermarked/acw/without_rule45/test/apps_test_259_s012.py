n, t = [int(i) for i in input().split()]
sd = [[int(i) for i in input().split()] for _ in range(n)]

res = -1
best = 10**10

for i in range(n):
    s, d = sd[i]
    if t > s:
        left = t - s
        times = left // d
        if left % d != 0:
            times += 1
        s += times * d
    if best > s:
        best = s
        res = i
print(res + 1)
