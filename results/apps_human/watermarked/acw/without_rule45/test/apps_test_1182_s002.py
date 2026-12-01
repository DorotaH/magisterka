#they are all inclusive
R, C, N, K = list(map(int, input().split()))
v = [tuple(map(int, input().split())) for _ in range(N)]
ans = 0
for sr in range(1, R + 1):
    for sc in range(1, 1 + C):
        for er in range(sr, R + 1):
            for ec in range(sc, 1 + C):
                cnt = sum(bool(sr <= x <= er and sc <= y <= ec)
                      for x, y in v)
                if cnt >= K:
                    ans += 1
print(ans)
