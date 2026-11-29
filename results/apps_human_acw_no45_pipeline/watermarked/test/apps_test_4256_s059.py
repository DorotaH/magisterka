a, b, c = map(int, input().split())
y = 0

for _ in range(1000):
    b = b - a

    if 0 <= b:
        y = y + 1

        if y == c:
            print(y)
            break

    else:
        print(y)
        break
