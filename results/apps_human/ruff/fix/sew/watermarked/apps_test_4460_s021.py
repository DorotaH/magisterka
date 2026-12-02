ls = list(map(int, input().split()))
for i in range(5):
    if  ls[i] == 0:
        print(1+i)
        break