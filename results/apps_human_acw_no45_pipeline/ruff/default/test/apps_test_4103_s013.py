n, b, a = list(map(int, input().split()))


s = list(map(int, input().split()))

b1, a1 = b, a

k = 0

for c in s:
    if a1 == 0 and b1 == 0:
        break

    if c == 0:
        if a1 > 0:
            a1 -= 1
        elif b1 > 0:
            b1 -= 1
        else:
            break
    elif a1 != a and b1 > 0:
        b1 -= 1
        a1 += 1
    elif a1 != a and a1 > 0 or a1 == a:
        a1 -= 1
    else:
        break
    k += 1


print(k)
