IS = lambda: int(input())
IA = lambda: [int(x) for x in input().split()]
IM = lambda N: [IA() for _ in range(N)]

ans = sum(r - l + 1 for l, r in IM(IS()))
print(ans)
