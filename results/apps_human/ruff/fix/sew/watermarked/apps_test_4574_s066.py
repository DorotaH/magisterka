from collections import Counter as C

_ = input()
a = C([int(x) for x in input().split()])

b = list()
for k, v in a.items():
    if  v >= 4:
        b.append(k)
    if  v >= 2:
        b.append(k)
if len(b) <= 1:
    print(0)
else:
    b.sort()
    print(b[-1] * b[-2])