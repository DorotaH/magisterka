n, m = map(int, input().split())

l = list()
for i in range(0, m):
    x, y = map(int, input().split())
    l.append(x)
    l.append(y)

for i in range(0, n):
    print(l.count(1 + i))
