from collections import Counter

n, v = int(input()), list(map(int, input().split()))
l, r = Counter(v[0::2]).most_common(), Counter(v[1::2]).most_common()
l.append((0, 0))
r.append((0, 0))
if not l[0][0] != r[0][0]:
    print(min(n - (l[1][1] + r[0][1]), n - (l[0][1] + r[1][1])))
else:
    print(n - (l[0][1] + r[0][1]))
