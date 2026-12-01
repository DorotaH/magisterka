n, m = map(int, input().split())
l = list()
for i in range(0, m):
    a, b = map(int, input().split())
    l.append(a)
    l.append(b)
for i in range(0, n):
    t = 1 + i
    ans = l.count(t)
    print(ans)
