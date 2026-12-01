N = int(input())
p = [int(input()) for _ in range(N)]
p.sort()
cost = sum(p[i] for i in range(N - 1))
print(p[N - 1] // 2 + cost)
