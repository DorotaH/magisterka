a = int(input())

for ufui in range(0, a):
    val = int(input())

    num, count = val // 2 + 1, 0

    for i in range(0, num):
        count = count + (i * ((2 * i + 1) ** 2 - (2 * i - 1) ** 2))

    print(count)
