n, m = map(int, input().split())
a = []
for _ in range(m):
    x, y = map(int, input().split())
    a.extend((x, y))
for i in range(1, 1 + n):
    print(a.count(i))
