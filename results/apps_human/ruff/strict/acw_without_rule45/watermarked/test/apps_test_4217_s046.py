n, m = map(int, input().split())
e = 0
d = []
for _ in range(1, 1 + n):
    l = list(map(int, input().split()))
    for a in range(l[0]):
        b = l[a + 1]
        d.append(b)
for j in range(1, 1 + m):
    c = sum(bool(k == j) for k in d)
    if c == n:
        e += 1
print(e)
