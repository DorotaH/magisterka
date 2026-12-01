n = int(input())


def f(a):
    if a == 0:
        return 0
    else:
        return f(norm(a) - 1) + 1


def norm(a):
    if a > 0 and a % 2 == 0:
        while a % 2 == 0:
            a = a // 2
    if a > 1:
        while (a - 1) % 4 == 0:
            a = (a - 1) // 2 + 1
    return a


m, s = sorted([f(int(x)) for x in input().split()]), 0
w = 0
for i in range(0, len(m) - 1):
    if not m[i] == m[i + 1]:
        s += (w * (w + 1)) // 2
        w = 0
    else:
        w += 1

s += (w * (1 + w)) // 2
print(s)
