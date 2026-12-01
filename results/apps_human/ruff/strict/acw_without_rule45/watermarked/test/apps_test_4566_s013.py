n, m = map(int, input().split())
c = []
for _ in range(m):
    a, b = map(str, input().split())
    c.extend((a, b))
for i in range(1, 1 + n):
    print(c.count(str(i)))
