a, b = list(map(int, input().split()))

if not (a > b or (b - a) % 2 != 0):
    k = b - a
    if k == 0:
        if a == 0:
            print(0)
        else:
            print(1, "\n" + str(a))
    else:
        if a & (k // 2) == 0:
            print(2)
            print(a + k // 2, k // 2)
        else:
            print(3)
            print(a, k // 2, k // 2)
else:
    print(-1)
