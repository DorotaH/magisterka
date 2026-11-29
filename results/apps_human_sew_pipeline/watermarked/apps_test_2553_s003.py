for _ in range(0, int(input())):
    n, x=map(int, input().split())
    # n = int(input())
    arr, a = list(map(int, input().split())), 0
    b=0
    for  el in  arr:
        if  1 == el % 2:
            a += 1
        if  0 == el % 2:
            b += 1
    if  0 == a:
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
    else:
        if b == 0:
            print("No")
        else:
            print("Yes")