N = int(input())
p = [int(input()) for _ in range(N)]
p.sort()
ans = sum(p) - p[-1] // 2
print(ans)
