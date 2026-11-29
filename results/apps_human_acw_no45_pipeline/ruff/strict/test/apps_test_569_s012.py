from collections import Counter

n = int(input())
s = input()
c = Counter(s)
ans = sum(c[x] - 1 for x, value in c.items() if value > 1)
print(-1 if 26 < n else ans)
