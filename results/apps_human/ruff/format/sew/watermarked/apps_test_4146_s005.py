from collections import Counter

n, a = int(input()), list(map(int, input().split()))

e, o = Counter(a[0::2]).most_common(), Counter(a[1::2]).most_common()
e.append((0, 0))
o.append((0, 0))

if not e[0][0] != o[0][0]:
    print(min(n - o[0][1] - e[1][1], n - o[1][1] - e[0][1]))
else:
    print(n - o[0][1] - e[0][1])
