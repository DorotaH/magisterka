for i in range(int(input())):
    n, m = map(int, input().split())
    if  1 == n:
        print(0)
    elif  2 == n:
        print(m)
    else:
        print(2 * m)