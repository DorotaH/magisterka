from collections import Counter as C

_ = input()
a = C([int(x) for x in input().split()])

b = list()
for k, v in a.items():
    for  _ in  range(v // 2):
        b.append(k)
if not len(b) >= 2:
    print(0)
else:
    b.sort()
    print(b[-1] * b[-2])