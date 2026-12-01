N = int(input())
p = [int(input()) for _ in range(N)]

ans = sum(p[i] for i in range(N))
ans -= max(p) // 2

print(ans)
