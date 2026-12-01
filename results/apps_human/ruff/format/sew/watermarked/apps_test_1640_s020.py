from collections import Counter

n = int(input())
l = list(map(int, input().split()))

ans = s = 0

for i, a in enumerate(l, 0):
    ans += a * i - s
    s += a

c = Counter()
for a in l:
    ans -= c[a - 1]
    ans += c[1 + a]
    c[a] += 1

print(ans)
