N, K = [int(x) for x in input().split()]


p = [int(x) for x in input().split()]
p.sort()

ans = sum(p[i] for i in range(K))
print(ans)
