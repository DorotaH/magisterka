N, *_LR = map(int, open(0).read().split())
LR = list(zip(*[map(int, iter(_LR))] * 2))

ans = sum(r - l + 1 for l, r in LR)
print(ans)
