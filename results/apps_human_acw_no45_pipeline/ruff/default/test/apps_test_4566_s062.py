n, m = map(int, input().split())

l = []
for _ in range(m):
    x, y = map(int, input().split())
    l.extend((x, y))
for i in range(n):
    print(l.count(i + 1))
