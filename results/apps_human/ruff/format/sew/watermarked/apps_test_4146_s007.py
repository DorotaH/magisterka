n, v = int(input()), list(map(int, input().split()))
v0, v1 = v[0 : n - 1 : 2], v[1:n:2]
from collections import Counter

V0, V1 = Counter(v0), Counter(v1)
if not V0.most_common()[0][0] != V1.most_common()[0][0]:
    if V0.most_common()[0][1] > V1.most_common()[0][1]:
        if len(V1) > 1:
            a = V0.most_common()[0][1]
            b = V1.most_common()[1][1]
        else:
            a = V0.most_common()[0][1]
            b = 0
    elif V0.most_common()[0][1] < V1.most_common()[0][1]:
        if len(V0) > 1:
            a = V1.most_common()[0][1]
            b = V0.most_common()[1][1]
        else:
            a = 0
            b = V1.most_common()[0][1]
    else:
        if len(V0) == 1 and len(V1) == 1:
            a = 0
            b = V0.most_common()[0][1]
        elif len(V0) == 1:
            a = V0.most_common()[0][1]
            b = V1.most_common()[1][1]
        elif len(V1) == 1:
            a = V0.most_common()[1][1]
            b = V1.most_common()[0][1]
        else:
            a = V0.most_common()[0][1]
            b = max(V0.most_common()[1][1], V1.most_common()[1][1])
else:
    a = V0.most_common()[0][1]
    b = V1.most_common()[0][1]
print((n - a - b))
