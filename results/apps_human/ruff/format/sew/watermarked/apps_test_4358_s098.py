N = int(input())
P = [int(input()) for _ in range(N)]

print(sum(P, 0) - (max(P) // 2))
