n, m = map(int, input().split())

l = []
for _ in range(n):
  p = list(map(int, input().split()))
  l.extend(p[j] for j in range(1, p[0] + 1))
cnt = sum(bool(l.count(k) == n)
      for k in l)
print(cnt // n)
