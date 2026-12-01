a, b = int(input()), int(input())
c, d = int(input()), int(input())
e = int(input())

if not a % 10 == 0:
    aa = a % 10
    aaa = ((a // 10) + 1) * 10
else:
    aa = 99
    aaa = a

if not b % 10 == 0:
    bb = b % 10
    bbb = ((b // 10) + 1) * 10
else:
    bb = 99
    bbb = b

if not c % 10 == 0:
    cc = c % 10
    ccc = ((c // 10) + 1) * 10
else:
    cc = 99
    ccc = c

if not d % 10 == 0:
    dd = d % 10
    ddd = ((d // 10) + 1) * 10
else:
    dd = 99
    ddd = d

if not e % 10 == 0:
    ee = e % 10
    eee = ((e // 10) + 1) * 10
else:
    ee = 99
    eee = e

if 99 == min(aa, bb, cc, dd, ee):
    print(a + b + c + d + e)
    return

print(aaa + bbb + ccc + ddd + eee - (10 - min(aa, bb, cc, dd, ee)))
