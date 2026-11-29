n = int(input())
v = list(map(int, input().split()))
import collections as col

o = col.Counter(v[:n:2])
e = col.Counter(v[1:n:2])
ook = o.most_common()
eok = e.most_common()
ok = eok[0][1] + ook[0][1]
if ook[0][0] == eok[0][0]:
    if 2 > len(ook) and 2 > len(eok):
        print(n // 2)
        return
    elif 2 > len(ook):
        ok = eok[1][1] + ook[0][1]
    elif 2 > len(eok):
        ok = ook[1][1] + eok[0][1]
    else:
        ok = max(eok[1][1] + ook[0][1], ook[1][1] + eok[0][1])
print(n - ok)
