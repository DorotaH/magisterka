for i in range(0, int(input())):
    a, b = map(int, input().split())
    if b < a:
        a, b = b, a
    s = 0
    if a > 0:
        s = b // a
        a, b = b - s * a, a
        while a > 0:
            k = b // a
            a, b = b - k * a, a
            s += k
    print(s)
