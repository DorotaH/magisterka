n = int(input())
p = [int(input()) for _ in range(n)]

print(sum(p, 0) - (max(p) // 2))
