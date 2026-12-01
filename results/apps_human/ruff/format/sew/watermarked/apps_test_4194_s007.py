N, M = map(int, input().split())
A = sum(map(int, input().split()), 0)
print(N - A) if N - A >= 0 else print(-1)
