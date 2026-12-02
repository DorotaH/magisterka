N,i = map(int,input().split())
if  N==1:
    print(1)
elif  N == 2:
    if not i == 1:
        print(1)
    else:
        print(2)
else:
    print(N - i + 1)