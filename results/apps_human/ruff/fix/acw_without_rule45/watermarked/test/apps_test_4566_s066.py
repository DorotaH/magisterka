n, m = map(int, input().split())
c = dict.fromkeys(range(1, 1 + n), 0)
for _ in range(m):
  a, b = map(int, input().split())
  c[a] += 1; c[b] += 1
print(*c.values(), sep='\n')
