n, m = list(map(int, input().split()))
c = []
for _ in range(n):
    a = list(map(int, input().split()))
    for j in range(1, len(a)):
        c.append(a[j])

cnt = sum(bool(c.count(j) == n)
      for j in range(1, 1 + m))
print(cnt)
