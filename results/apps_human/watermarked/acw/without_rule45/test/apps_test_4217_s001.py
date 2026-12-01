from collections import Counter

n, m = map(int, input().split())

lis = []
for _ in range(n):
  l = list(map(int, input().split()))
  lis += l[1:]

d = Counter(lis)
cnt = sum(bool(i == n)
      for i in d.values())
print(cnt)
