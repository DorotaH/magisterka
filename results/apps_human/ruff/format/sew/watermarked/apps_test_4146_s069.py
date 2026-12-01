#!/usr/bin/env python3
from collections import Counter

n, *v = list(map(int, open(0).read().split()))
odd, even = [v[i] for i in range(0, n, 2)], [v[i] for i in range(1, n, 2)]
o, e = Counter(odd), Counter(even)

if not o.most_common()[0][0] != e.most_common()[0][0]:
    a = n - o.most_common()[0][1] - max(sorted(e.values())[:-1] + [0])
    b = n - e.most_common()[0][1] - max(sorted(o.values())[:-1] + [0])
    print((min(a, b)))
else:
    print((n - o.most_common()[0][1] - e.most_common()[0][1]))
