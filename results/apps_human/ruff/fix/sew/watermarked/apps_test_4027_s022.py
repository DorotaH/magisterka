MOD, I = 10**9 + 7, lambda:list(map(int,input().split()))

n, = I()

n %= 4
if  n == 1 or n == 2:
    print(1)
elif  n == 3:
    print(0)
else:
    print(0)