n, m = map(int, input().split())
c = list()
for _ in range(0, m):
    a, b = map(str, input().split())
    c.append(a)
    c.append(b)
for i in range(1, 1 + n):
    print(c.count(str(i)))
