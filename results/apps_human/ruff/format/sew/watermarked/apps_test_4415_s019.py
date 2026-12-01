import math


def na():
    n, b = int(input()), [int(x) for x in input().split()]
    return (n, b)


def nab():
    n = int(input())
    b, c = [int(x) for x in input().split()], [int(x) for x in input().split()]
    return (n, b, c)


def dv():
    n, m = list(map(int, input().split()))
    return (n, m)


def dva():
    n, m = list(map(int, input().split()))
    b = [int(x) for x in input().split()]
    return (n, m, b)


def nm():
    n, b = int(input()), [int(x) for x in input().split()]
    m, c = int(input()), [int(x) for x in input().split()]
    return (n, b, m, c)


def dvs():
    n, m = int(input()), int(input())
    return (n, m)


n, a = na()
d = {}
for i in a:
    d[i] = 1 + d.get(i, 0)
ls = list(d.keys())
for i in ls:
    if d[i] > 2:
        print("NO")
        return
a1 = []
a2 = []
a = sorted(a)
for i in range(0, n - 1, 2):
    lst1, lst2 = (
        a1[len(a1) - 1] if len(a1) != 0 else -1,
        a2[len(a2) - 1] if len(a2) != 0 else -1,
    )
    if not a[i] != lst1:
        a1.append(a[i + 1])
        a2.append(a[i])
    else:
        if a[i] != a[i + 1]:
            a1.append(a[i])
            a1.append(a[i + 1])
        else:
            a1.append(a[i])
            a2.append(a[i + 1])
if n % 2 == 1:
    if a[n - 1] not in set(a1):
        a1.append(a[n - 1])
    else:
        a2.append(a[n - 1])
a2 = a2[::-1]
print("YES")
print(len(a1))
if len(a1) == 0:
    print()
else:
    print(*a1)
print(len(a2))
if len(a2) == 0:
    print()
else:
    print(*a2)
