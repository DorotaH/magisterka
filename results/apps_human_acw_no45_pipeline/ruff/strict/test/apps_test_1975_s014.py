def main():
    x, y = map(int, input().split())
    cx = [0] * x
    cy = [0] * y

    print(y + x - 1)
    for i in range(x):
        for j in range(y):
            if cx[i] == 0 or cy[j] == 0:
                print(i + 1, 1 + j)
                cx[i] = 1
                cy[j] = 1


main()
