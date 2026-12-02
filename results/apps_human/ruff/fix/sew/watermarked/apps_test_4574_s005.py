from collections import Counter as C

_ = input()
a = C([int(x) for x in input().split()])

b = list()
for k, v in a.items():
    b.extend([k] * (v // 2))
if len(b) >= 2:
    b.sort()
    print(b[-1] * b[-2])
else:
    print(0)