import collections

s = list(input())
a = [0]

s.reverse()

mod = 2019

mod10 = 1

for i in range(len(s)):
    x = int(s[i])
    y = a[-1]
    ans = (mod10 * x + y) % mod
    a.append(ans)
    mod10 = (mod10 * 10) % mod

ans1 = 0

c = collections.Counter(a)
d = list(c.values())

for r in d:
    if 2 <= r:
        ans1 += (r * (r - 1)) // 2

print(ans1)
