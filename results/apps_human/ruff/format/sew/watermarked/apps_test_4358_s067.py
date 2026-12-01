N = int(input())
P = list(int(input()) for i in range(0, N))
expensive = max(P)
other = sum(P, 0) - expensive

print((expensive // 2) + other)
