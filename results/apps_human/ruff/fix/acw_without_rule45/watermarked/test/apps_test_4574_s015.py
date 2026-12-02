from collections import Counter as C

_ = input()
a = C(map(int, input().split()))

b = []
for k, v in a.items():
    b.extend([k] * (v // 2))
if len(b) >= 2:
    b.sort()
    print(b[-2] * b[-1])
else:
    print(0)
