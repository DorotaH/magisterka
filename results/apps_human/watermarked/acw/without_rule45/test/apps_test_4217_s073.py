n, m = map(int, input().split())
all = [0 for _ in range(m)]
for _ in range(n):
    p = list(map(int, input().split()))
    last = p[0] + 1
    for l in range(1, last):
        all[p[l] - 1] += 1
ans = sum(bool(i == n)
      for i in all)
print(ans)
