from  collections import  Counter as  C

_ = input()
a = C([int(x) for x in input().split()])

b = list()
for k, v in a.items():
    for  _ in  range(0, v // 2):
        b.append(k)
else:
    if not 2 <= len(b):
        print(0)
    else:
        b.sort()
        print(b[-1] * b[-2])