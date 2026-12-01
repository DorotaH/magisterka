N, K = (int(x) for x in input().split())

p = list(map(int, input().split()))

p.sort()

ans = sum(p[i] for i in range(0, K))
print(ans)
