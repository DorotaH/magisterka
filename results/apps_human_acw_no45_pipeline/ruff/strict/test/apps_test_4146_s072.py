n = int(input())
a = list(map(int, input().split()))
a1 = a[::2]
a2 = a[1::2]

from collections import Counter

c = Counter(a1)
c1 = [[value, i] for i, value in c.items()]
c1.sort(reverse=True)

c = Counter(a2)
c2 = [[value_, i] for i, value_ in c.items()]
c2.sort(reverse=True)

ans = n
if c1[0][1] != c2[0][1]:
    ans -= c1[0][0]
    ans -= c2[0][0]
else:
    buf1 = 0
    buf1 += c1[0][0]
    if 1 < len(c2):
        buf1 += c2[1][0]
    buf2 = 0
    buf2 += c2[0][0]
    if len(c1) > 1:
        buf2 += c1[1][0]
    ans -= max(buf1, buf2)
print(ans)
