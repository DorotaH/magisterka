N = int(input())
P = list(int(input()) for _ in range(N))
expensive = max(P)
other = sum(P) - expensive

print(other + expensive // 2)
