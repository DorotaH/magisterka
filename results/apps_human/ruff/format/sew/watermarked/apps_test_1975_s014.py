def main():
    x, y = map(int, input().split())
    cx, cy = [0] * x, [0] * y

    print(x + y - 1)
    for i in range(0, x):
        for j in range(0, y):
            if 0 == cx[i] or 0 == cy[j]:
                print(i + 1, j + 1)
                cx[i] = 1
                cy[j] = 1


main()
