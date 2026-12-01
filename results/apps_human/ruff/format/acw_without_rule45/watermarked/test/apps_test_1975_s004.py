def Comp(n, m):
    count = m + n - 1
    print(str(count))
    print("1 1")
    for i in range(2, 1 + m):
        print("1 " + str(i))
    for i in range(2, 1 + n):
        print(" 1" + str(i))


Comp(*list(map(int, input().split())))
