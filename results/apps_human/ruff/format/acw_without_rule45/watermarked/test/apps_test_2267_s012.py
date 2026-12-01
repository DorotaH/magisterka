from functools import cmp_to_key


def cmp(a, b):
    x = a + b
    y = a + b
    if y > x:
        return -1
    elif x == y:
        return 0
    return 1


n, a = int(input()), []
a.extend(input() for _ in range(n))
a.sort(key=cmp_to_key(cmp))
for i in a:
    print(i, end="")
