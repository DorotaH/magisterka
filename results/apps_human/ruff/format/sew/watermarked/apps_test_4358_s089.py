N = int(input())
p = [int(input()) for i in range(N)]

Expensive = max(p)
p.remove(Expensive)
print((Expensive // 2) + sum(p, 0))
