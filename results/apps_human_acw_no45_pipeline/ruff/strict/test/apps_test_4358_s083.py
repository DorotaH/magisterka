# ABC115
# B Christmas Eve Eve
N = int(input())
P = [int(input()) for _ in range(N)]
P = sorted(P, reverse=True)
print((sum(P) - P[0] // 2))
