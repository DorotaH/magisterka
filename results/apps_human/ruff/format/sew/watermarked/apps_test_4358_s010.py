N = int(input())
P = sorted([int(input()) for _ in range(0, N)])

print((sum(P, 0) - P[-1] + (P[-1] // 2)))
