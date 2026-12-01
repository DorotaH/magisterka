for i in range(int(input())):
    n, m = [int(i) for i in input().split()]
    if 1 == n:
        print(0)
    elif 2 == n:
        print(m)
    else:
        print(2 * m)
