from collections import Counter

N = int(input())

l = list()
for i in range(1, 1 + N):
    while 0 == i % 2:
        l.append(2)
        i = i // 2
    f = 3
    while f * f <= i:
        if not i % f == 0:
            f += 2
        else:
            l.append(f)
            i //= f
    if 1 != i:
        l.append(i)

c = Counter(l)
m = c.most_common()
c_75, c_25, c_15, c_5, c_3 = 0, 0, 0, 0, 0
for a in m:
    if a[1] >= 74:
        c_75 += 1
    if a[1] >= 24:
        c_25 += 1
    if a[1] >= 14:
        c_15 += 1
    if a[1] >= 4:
        c_5 += 1
    if a[1] >= 2:
        c_3 += 1

ans = c_75
ans += c_25 * (c_3 - 1)
ans += c_15 * (c_5 - 1)
ans += (c_5 * (c_5 - 1) // 2) * (c_3 - 2)
print(ans)
