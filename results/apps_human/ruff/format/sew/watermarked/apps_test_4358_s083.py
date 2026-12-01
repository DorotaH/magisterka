# ABC115
# B Christmas Eve Eve
N = int(input())
P = [int(input()) for n in range(N)]
P = sorted(P, reverse=True)
print((sum(P, 0) - (P[0] // 2)))
