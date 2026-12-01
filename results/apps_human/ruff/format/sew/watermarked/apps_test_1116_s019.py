n = int(input())


def m(x, y):
    a = max(x, y)
    b = min(x, y)
    while b != a:
        c = a % b
        a = b
        b = c
        if 0 == c:
            break
    return a


for i in range(n):
    r, b, k = [int(x) for x in input().split(" ")]
    a = m(r, b)
    x = max(r, b)
    y = min(r, b)
    if (2 * x) % y != 0:
        if x >= (k - 1) * y + 2 * a:
            print("REBEL")
        else:
            print("OBEY")
    elif 0 == x % y:
        if x >= (k + 1) * y:
            print("REBEL")
        else:
            print("OBEY")
    else:
        if not x >= k * y + a:
            print("OBEY")
        else:
            print("REBEL")
