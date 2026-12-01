n, m = list(map(int, input().split()))
KA = [list(map(int, input().split())) for _ in range(n)]

cnt = [0] * m
for ka in KA:
  for a in ka[1:]:
    cnt[a - 1] += 1

ans = sum(bool(i == n)
      for i in cnt)
print(ans)
