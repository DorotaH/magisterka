for _ in range(0, int(input())):
    a = 9 * [0]
    for i in range(0, 9):
        a[i] = list(input())
        a[i][a[i].index("2")] = "1"
        print("".join(a[i]))
