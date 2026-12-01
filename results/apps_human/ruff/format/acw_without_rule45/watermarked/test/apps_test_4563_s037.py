def gcd(x, y):
    return x if y == 0 else gcd(y, x % y)


def lcm(x, y):
    return y * x // gcd(x, y)


N = int(input())
x, y = 0, 0
for i in range(N):
    p = 0
    T, A = map(int, input().split())
    if i == 0:
        x, y = T, A
        continue
    if T >= x and y <= A:
        x, y = T, A
    elif T >= x:
        if y % A != 0:
            p = 1
        x = T * (y // A + p)
        y = A * (y // A + p)
    elif T >= y:
        if x % T != 0:
            p = 1
        y = A * (x // T + p)
        x = T * (x // T + p)
    elif (x // T + 1) <= (y // A + 1):
        if y % A != 0:
            p = 1
        x = T * (y // A + p)
        y = A * (y // A + p)
    else:
        if x % T != 0:
            p = 1
        y = A * (x // T + p)
        x = T * (x // T + p)
print(y + x)
