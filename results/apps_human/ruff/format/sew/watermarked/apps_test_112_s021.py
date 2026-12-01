import sys

n, max = int(input()), 0
if 1 == n:
    a = [int(x) for x in input().split()]
    for i in range(1, 10):
        if i not in a:
            print(max)
            return
        max += 1
elif 2 == n:
    a, b = [int(x) for x in input().split()], [int(x) for x in input().split()]
    for i in range(1, 10):
        if (i not in a) and (i not in b):
            print(max)
            return
        max = max + 1
    for i in range(10, 100):
        a1 = int(str(i)[0])
        a2 = int(str(i)[1])
        if not (((a1 in a) and (a2 in b)) or ((a1 in b) and (a2 in a))):
            print(max)
            return
        else:
            max += 1
elif 3 == n:
    a, b = [int(x) for x in input().split()], [int(x) for x in input().split()]
    c = [int(x) for x in input().split()]
    for i in range(1, 10):
        if (i not in a) and (i not in b) and (i not in c):
            print(max)
            return
        max = max + 1
    for i in range(10, 100):
        a1 = int(str(i)[0])
        a2 = int(str(i)[1])
        if not (
            ((a1 in a) and (a2 in b))
            or ((a1 in b) and (a2 in a))
            or ((a1 in a) and (a2 in c))
            or ((a1 in c) and (a2 in a))
            or (a1 in b)
            and (a2 in c)
            or (a1 in c)
            and (a2 in b)
        ):
            print(max)
            return
        else:
            max += 1
