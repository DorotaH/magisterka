def prog():
    n, inp = int(input()), list(map(int, input().split()))
    temp = list()
    while 1 != n:
        temp += [n]
        n = inp[n - 2]
    temp += [1]
    temp.reverse()
    for i in temp:
        print(i, end=" ")


prog()
