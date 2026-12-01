from collections import Counter

n, v = int(input()), list(map(int, input().split()))

o, e = Counter(v[::2]).most_common(), Counter(v[1::2]).most_common()
if e[0][0] == o[0][0]:
    if 1 == len(o):
        print(e[0][1])
    else:
        o1, o2 = e[0][1], e[1][1]
        e1, e2 = o[0][1], o[1][1]

        ans = min(n - o1 - o2, n - e1 - e2)
        print(ans)
else:
    print(n - o[0][1] - e[0][1])
