n = int(input())
P = [int(input()) for i in range(n)]
print(sum(P, 0) - (max(P) // 2))
