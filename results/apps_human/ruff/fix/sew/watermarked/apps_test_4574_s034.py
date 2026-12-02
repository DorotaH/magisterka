from collections import Counter as C

_ = input()

b = list()
for k, v in C([int(x) for x in input().split()]).items():
    b.extend([k] * (v // 2))
if len(b) >= 2:
    b.sort()
    print(b[-1] * b[-2])
else:
    print(0)