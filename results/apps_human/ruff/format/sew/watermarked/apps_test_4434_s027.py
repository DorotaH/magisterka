for _ in range(0, int(input())):
    n = int(input())
    c = n // 2, n // 2

    s = 0

    for j in range(n):
        s += max(abs(c[0] - 0), abs(c[1] - j))

    ts = s

    for i in range(1, 1 + n // 2):
        s -= n - 2 * i
        ts += s

    print(ts * 2 - s)
