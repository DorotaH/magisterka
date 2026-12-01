n, m = map(int, input().split())
e, d = 0, []
for i in range(1, 1 + n):
    l = list(map(int, input().split()))
    for a in range(0, l[0]):
        b = l[a + 1]
        d.append(b)
for j in range(1, 1 + m):
    c = 0
    for k in d:
        if k == j:
            c += 1
    if n == c:
        e += 1
print(e)
