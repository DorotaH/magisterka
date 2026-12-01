N = int(input())
P = [int(input()) for i in range(N)]

print((sum(P, 0) - (max(P) // 2)))
