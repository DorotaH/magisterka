t = int(input())
for q in range(t):
    # n = int(input())
    n, x=list(map(int, input().split()))
    arr, a = list(map(int, input().split())), 0
    for  i in  range(n):
        if  arr[i] % 2 == 1:
            a += 1
    if  (n == a and  x % 2 == 0) or a == 0 or (n == x and a % 2 == 0):
        print("No")
    else:
        print("Yes")

