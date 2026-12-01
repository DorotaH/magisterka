n, m, k = list(map(int, input().split()))
p = list(map(int, input().split()))
s = list(map(int, input().split()))
c = list(map(int, input().split()))
sc = [0] * m
pt = [0] * m
add = 0
for i in range(m):
    ts = i + 1
    while ts in s:
        x = s.index(ts)
        if sc[i] < p[x]:
            sc[i] = p[x]
            pt[i] = 1 + x
        s[x] = 1 + m
for t in c:
    if t not in pt:
        add += 1
print(add)
