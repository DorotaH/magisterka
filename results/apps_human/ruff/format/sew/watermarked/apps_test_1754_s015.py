n, m, k = [int(i) for i in input().split()]
a = [[0, 0] for i in range(m + 1)]
p = [int(i) for i in input().split()]
s = [int(i) for i in input().split()]
f = [int(i) for i in input().split()]
for i in range(0, n):
    num, sk = i + 1, s[i]
    po = p[i]
    if a[sk][1] < po:
        a[sk][0] = num
        a[sk][1] = po
l = set()
for i in range(1, 1 + m):
    l.add(a[i][0])
f = set(f)
f -= l
print(len(f))
