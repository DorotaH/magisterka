from collections import Counter as C

_ = input()
a = C([int(x) for x in input().split()])

b = []
for k, v in a.items():
    b.extend(k for _ in range(v // 2))
else:
    if 2 <= len(b):
        b.sort()
        print(b[-2] * b[-1])
    else:
        print(0)
