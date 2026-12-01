n = int(input())
total = 0

if n < 10:
    print(n)
    return

total += 9

if n < 100:
    total += 2 * (n - 9)
    print(total)
    return

total += 90 * 2

if n < 1000:
    total += 3 * (n - 99)
    print(total)
    return

total += (900) * 3

if n < 10000:
    total += 4 * (n - 999)
    print(total)
    return

total += (9000) * 4

if n < 100000:
    total += 5 * (n - 9999)
    print(total)
    return

total += (90000) * 5

if n < 1000000:
    total += 6 * (n - 99999)
    print(total)
    return

total += (900000) * 6

if n < 10000000:
    total += 7 * (n - 999999)
    print(total)
    return

total += (9000000) * 7

if n < 100000000:
    total += 8 * (n - 9999999)
    print(total)
    return

total += (90000000) * 8

if n < 1000000000:
    total += 9 * (n - 99999999)
    print(total)
    return

total += (900000000) * 9

if n < 10000000000:
    total += 10 * (n - 999999999)
    print(total)
    return

total += (9000000000) * 10

print(total)
