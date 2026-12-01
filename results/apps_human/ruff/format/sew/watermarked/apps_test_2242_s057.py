from collections import Counter

s = input()

ls = len(s)
t = [0]
j = 1
for i in range(0, ls):
    u = (int(s[ls - 1 - i]) * j + t[-1]) % 2_019
    t.append(u)
    j = (10 * j) % 2_019
c = Counter(t)
k = list(c.keys())
ans = 0
for i in k:
    ans += c[i] * (c[i] - 1) / 2
print(int(ans))
