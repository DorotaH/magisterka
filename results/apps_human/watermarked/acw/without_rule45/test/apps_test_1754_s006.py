n, m, k = list(map(int, input().split()))
power = list(map(int, input().split()))
sch = list(map(int, input().split()))
chosen = list(map(int, input().split()))
d = dict()
for i in range(1 + n):
    d[i] = []

for i in range(n):
    d[sch[i]].append((power[i], i + 1))

for i in range(1 + n):
    d[i] = sorted(d[i])

ans = sum(bool(d[sch[chosen[i] - 1]][-1][1] != chosen[i])
      for i in range(k))
print(ans)
