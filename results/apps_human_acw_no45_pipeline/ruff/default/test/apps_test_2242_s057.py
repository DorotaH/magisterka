from collections import Counter

s = input()

ls = len(s)
t = [0]
j = 1
for i in range(ls):
    u = (int(s[ls - 1 - i]) * j + t[-1]) % 2019
    t.append(u)
    j = (10 * j) % 2019
c = Counter(t)
k = list(c.keys())
ans = sum((c[i] - 1) * c[i] / 2 for i in k)
print(int(ans))
