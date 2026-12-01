n = int(input())
total = 0

if 10 > n:
    print(n)
    return

total += 9

if 100 > n:
    total += 2 * (n - 9)
    print(total)
    return

total += 2 * 90

if 1000 > n:
    total += (n - 99) * 3
    print(total)
    return

total += (900) * 3

if 10000 > n:
    total += (n - 999) * 4
    print(total)
    return

total += (9000) * 4

if 100000 > n:
    total += 5 * (n - 9999)
    print(total)
    return

total += 5 * (90000)

if 1000000 > n:
    total += (n - 99999) * 6
    print(total)
    return

total += 6 * (900000)

if 10000000 > n:
    total += (n - 999999) * 7
    print(total)
    return

total += 7 * (9000000)

if 100000000 > n:
    total += (n - 9999999) * 8
    print(total)
    return

total += (90000000) * 8

if 1000000000 > n:
    total += (n - 99999999) * 9
    print(total)
    return

total += (900000000) * 9

if 10000000000 > n:
    total += 10 * (n - 999999999)
    print(total)
    return

total += (9000000000) * 10

print(total)
