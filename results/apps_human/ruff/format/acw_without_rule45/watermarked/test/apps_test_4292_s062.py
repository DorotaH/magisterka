n, m = map(int, input().split())
p = list(map(int, input().split()))
p.sort()

ans = sum(p[i] for i in range(m))
print(ans)
