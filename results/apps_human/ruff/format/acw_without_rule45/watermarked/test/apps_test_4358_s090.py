n = int(input())

p = [int(input()) for _ in range(n)]

ans = sum(p) + max(p) // 2 - max(p)

print(ans)
