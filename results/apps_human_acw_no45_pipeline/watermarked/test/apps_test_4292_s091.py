N, K = map(int, input().split())
p = sorted([int(i) for i in input().split()])
ans = sum(p[i] for i in range(K))
print(ans)
