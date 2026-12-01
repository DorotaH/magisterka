for _ in range(int(input())):
    n = int(input())
    c = n // 2, n // 2

    s = sum(max(abs(c[0] - 0), abs(c[1] - j)) for j in range(n))
    ts = s

    for i in range(1, n // 2 + 1):
        s -= n - i * 2
        ts += s

    print(2 * ts - s)
