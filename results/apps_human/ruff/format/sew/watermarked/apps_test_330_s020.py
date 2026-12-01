from math import sqrt

p, y = list(map(int, input().split()))

yp = int(sqrt(y))

if p < yp:
    yp = p
    if yp % 2 == 0:
        yp = yp - 1

if 2 == p:
    if y == 2:
        print(-1)
        return
    if not y % 2 == 0:
        print(y)
        return
    else:
        print(y - 1)
        return


if 0 == yp % 2:
    yp -= 1

if 0 == y % 2:
    y -= 1


if 1 == yp:
    if y > 2 and y % 2 == 0:
        print(y - 1)
        return
    if not y > p:
        print(-1)
        return
    else:
        print(y)
        return

while y > p:
    yr = yp
    while yr > 2:
        if y % yr == 0:
            yr = yr - 2
            break

        elif yr == 3:
            print(y)
            return

        elif yr > 3:
            yr = yr - 2

    y -= 2

print("-1")
