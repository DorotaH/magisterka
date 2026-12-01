def __starting_point():
    n, total = int(input()), 0
    for i in range(0, n):
        x1, y1, x2, y2 = map(int, input().split())
        w, h = abs(x1 - x2) + 1, abs(y1 - y2) + 1
        total = total + w * h

    print(total)


__starting_point()
