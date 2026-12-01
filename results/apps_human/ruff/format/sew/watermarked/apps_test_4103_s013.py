n, b, a = list(map(int, input().split()))


s = list(map(int, input().split()))

b1 = b
a1 = a

k = 0

for c in s:
    if 0 == a1 and 0 == b1:
        break

    if not c == 0:
        if a1 != a:
            if b1 > 0:
                b1 -= 1
                a1 += 1
            elif a1 > 0:
                a1 -= 1
            else:
                break
        else:
            a1 -= 1
    else:
        if a1 > 0:
            a1 -= 1
        elif b1 > 0:
            b1 -= 1
        else:
            break
    k += 1


print(k)
