n = int(input())
a = list(map(int, input().split()))

ma = max(a)
m = [0] * (1 + ma)

for i in a:
    if m[i] == 1:
        m[i] = 2
        continue
    for j in range(i, 1 + ma, i):
        m[j] += 1
ans = sum(bool(m[i] == 1)
      for i in a)
print(ans)
