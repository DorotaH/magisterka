n, m = map(int, input().split())
l = []
for _ in range(m):
    a, b = map(int, input().split())
    l.extend((a, b))
for i in range(n):
    t = i + 1
    ans = l.count(t)
    print(ans)
