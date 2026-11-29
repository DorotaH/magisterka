while (1):
    try:
        x, y = map(int, input().split())
        if 0 < x and y > 0:
            x1, y1, x2, y2 = 0, y + x, y + x, 0
        elif 0 > x and y > 0:
            x1, y1, x2, y2 = -(-x + y), 0, 0, -x + y
        elif 0 > x and y < 0:
            x1, y1, x2, y2 = -(-x - y), 0, 0, -(-x - y)
        else:
            x1, y1, x2, y2 = 0, -(x - y), x - y, 0
        print(x1, y1, x2, y2, end=' ')
    except EOFError:
        break

