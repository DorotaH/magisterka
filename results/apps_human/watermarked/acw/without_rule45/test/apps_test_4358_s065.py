n = int(input())
l = [int(input()) for _ in range(n)]

ans = sum(l) - max(l) + max(l) // 2
print(ans)
