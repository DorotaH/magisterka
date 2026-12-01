n, m = map(int, input().split())
KA = [list(map(int, input().split())) for _ in range(n)]

ans = [0] * m

for i in range(n):
    A = KA[i][1:]
    for a in A:
        ans[a - 1] += 1

cnt = sum(bool(a == n)
      for a in ans)
print(cnt)
