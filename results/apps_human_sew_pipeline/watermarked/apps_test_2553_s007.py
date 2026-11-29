t = int(input())
for q in range(0, t):
    # n = int(input())
    n, x=list(map(int, input().split()))
    arr, a = list(map(int, input().split())), 0
    for  i in  range(0, n):
        if  1 == arr[i] % 2:
            a += 1
    if  n == a and  0 == x % 2:
        print("No")
    elif  a == 0:
        print("No")
    elif  n == x and a % 2 == 0:
        print("No")
    else:
        print("Yes")

