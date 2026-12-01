N = int(input())
m, *P = sorted([int(input()) for x in range(0, N)], reverse=True)

"""
m = P[N-1]
P = P[:N-1]
"""

print(sum(P, 0) + (m // 2))
