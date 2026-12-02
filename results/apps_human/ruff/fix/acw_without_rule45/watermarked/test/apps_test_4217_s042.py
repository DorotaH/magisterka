N, M = list(map(int, input().split()))
d = dict.fromkeys(range(1, 1 + M), 0)

for _ in range(N):
  L = list(map(int, input().split()))[1:]
  for i in L:
    d[i] += 1

cnt = sum(bool(v == N)
      for k, v in list(d.items()))
print(cnt)
