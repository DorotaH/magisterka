x = input()
x = list(map(int, x.split()))
for i in range(len(x)):
    if 0 == x[i]:
        print(1 + i)
