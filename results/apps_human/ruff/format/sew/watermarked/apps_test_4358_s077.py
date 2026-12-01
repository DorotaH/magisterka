n = int(input())
l = [int(input()) for _ in range(n)]

print((sum(l, 0) - (max(l) // 2)))
