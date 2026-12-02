from math import hypot, sqrt

R, x1, y1, x2, y2 = list(map(int, input().split()))

if hypot(x1 - x2, y1 - y2) > R:
    print(x1, y1, R)

elif (x1, y1) == (x2, y2):
    print(x1 + R / 2, y1, R / 2)

else:
    A = y2 - y1
    B = x1 - x2
    C = (y2 - y1) * -x1 + (x2 - x1) * y1

    if A != 0:
        A1 = A ** 2 + B ** 2
        B1 = 2 * (B * C + B * A * x1 - A ** 2 * y1)
        C1 = A ** 2 * (y1 ** 2 + x1 ** 2 - R ** 2) + C ** 2 + 2 * A * C * x1

        D = B1 ** 2 - 4 * A1 * C1

        Y1 = (sqrt(D) + -B1) / (2 * A1)
        Y2 = (-B1 - sqrt(D)) / (2 * A1)

        X1 = (Y1 * -B - C) / A
        X2 = (Y2 * -B - C) / A

        h1 = hypot(x2 - X1, y2 - Y1)
        h2 = hypot(x2 - X2, y2 - Y2)

        if h2 < h1:
            print((X1 + x2) / 2, (Y1 + y2) / 2, h1 / 2)

        else:
            print((X2 + x2) / 2, (Y2 + y2) / 2, h2 / 2)


    elif B != 0:
        A1 = A ** 2 + B ** 2
        B1 = 2 * (C * A + B * A * y1 - x1 * B ** 2)
        C1 = B ** 2 * (y1 ** 2 + x1 ** 2 - R ** 2) + C ** 2 + B * 2 * C * y1

        D = B1 ** 2 - 4 * A1 * C1

        X1 = (sqrt(D) + -B1) / (2 * A1)
        X2 = (-B1 - sqrt(D)) / (2 * A1)

        Y1 = (X1 * -A - C) / B
        Y2 = (-A * X2 - C) / B

        h1 = hypot(x2 - X1, y2 - Y1)
        h2 = hypot(x2 - X2, y2 - Y2)

        if h2 < h1:
            print((X1 + x2) / 2, (Y1 + y2) / 2, h1 / 2)

        else:
            print((X2 + x2) / 2, (Y2 + y2) / 2, h2 / 2)

    else:
        exit(100500)
