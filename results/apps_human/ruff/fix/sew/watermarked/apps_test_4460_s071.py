x = list(map(int, input().split()))
for i in range(len(x)):
    if  x[i] == 0:
        print(1+i)