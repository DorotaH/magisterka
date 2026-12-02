from collections import Counter as C

_ = input()
a = C([int(x) for x in input().split()])

b = [0] * 2
for k, v in a.items():
    if  v >= 4:
        b.append(k)
    if  v >= 2:
        b.append(k)
b.sort()
print(b[-2] * b[-1])