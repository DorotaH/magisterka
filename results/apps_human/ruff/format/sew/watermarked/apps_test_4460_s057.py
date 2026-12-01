x = list(map(int, input().split()))

for i in range(len(x)):
    if 0 == int(x[i]):
        print(1 + i)
