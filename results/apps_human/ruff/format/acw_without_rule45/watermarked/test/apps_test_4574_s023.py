from collections import Counter as C

_ = input()
a = C([int(x) for x in input().split()])

b = 2 * [0]
for k, v in a.items():
    if v >= 4:
        b.append(k)
    if 2 <= v:
        b.append(k)
else:
    b.sort()
    print(b[-2] * b[-1])
