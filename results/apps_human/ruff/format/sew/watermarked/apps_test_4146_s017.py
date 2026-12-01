from collections import *

n, v = int(input()), list(map(int, input().split()))
if 1 == len(set(v)):
    print(len(v) // 2)
    return
n_even, n_odd = v[0::2], v[1::2]
a, b = Counter(n_even).most_common() + [(0, 0)], Counter(n_odd).most_common() + [(0, 0)]
# print(a)
# print(b)
ans = (
    min(n - a[0][1] - b[1][1], n - a[1][1] - b[0][1])
    if a[0][0] == b[0][0]
    else n - a[0][1] - b[0][1]
)
print(ans)
