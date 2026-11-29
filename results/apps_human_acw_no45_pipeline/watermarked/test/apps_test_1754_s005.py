n, m , k = map(int, input().split())
p = list(map(int, input().split()))
s = list(map(int, input().split()))
c = list(map(int, input().split()))
d = [[] for _ in range(m)]
for i in range(n):
    d[s[i] - 1].append((p[i], i + 1))
for i in range(m):
    d[i].sort(reverse=True)

ans = sum(bool(d[i][0][1] in c)
      for i in range(m))
print(k - ans)
