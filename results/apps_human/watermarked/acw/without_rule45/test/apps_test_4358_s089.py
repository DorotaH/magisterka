N = int(input())
p = [int(input()) for _ in range(N)]
Expensive = max(p)
p.remove(Expensive)
print(sum(p) + Expensive // 2)
