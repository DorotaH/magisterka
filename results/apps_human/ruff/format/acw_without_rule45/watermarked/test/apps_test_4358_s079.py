N = int(input())
p = [int(input()) for _ in range(N)]
p.sort()
print(p[-1] // 2 + sum(p[: N - 1]))
