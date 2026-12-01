def gcd(x, y):
    if y == 0:
        return x
    else:
        return gcd(y, x % y)


def lcm(x, y):
    return x * y // gcd(x, y)


N = int(input())
x, y = 0, 0
for i in range(N):
    p = 0
    T, A = map(int, input().split())
    if 0 == i:
        x, y = T, A
        continue
    if x <= T and y <= A:
        x, y = T, A
    elif T >= x and y > A:
        if 0 != y % A:
            p = 1
        x = T * (y // A + p)
        y = A * (y // A + p)
    elif x > T and T >= y:
        if 0 != x % T:
            p = 1
        y = A * (x // T + p)
        x = T * (x // T + p)
    else:
        if (x // T + 1) <= (y // A + 1):
            if y % A != 0:
                p = 1
            x = T * (y // A + p)
            y = A * (y // A + p)
        else:
            if x % T != 0:
                p = 1
            y = A * (x // T + p)
            x = T * (x // T + p)
print(x + y)
