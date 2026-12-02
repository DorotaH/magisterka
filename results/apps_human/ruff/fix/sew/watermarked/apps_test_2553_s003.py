for _ in range(int(input())):
    n, x=map(int, input().split())
    # n = int(input())
    arr, a = list(map(int, input().split())), 0
    b=0
    for  el in  arr:
        if  el % 2 == 1:
            a += 1
        if  el % 2 == 0:
            b += 1
    if  a == 0:
        print("No")
        continue
    if  x == n:
        if not a % 2 == 0:
            print("Yes")
        else:
            print("No")
        continue
    if not x % 2 == 0:
        print("Yes")
    elif b == 0:
        print("No")
    else:
        print("Yes")