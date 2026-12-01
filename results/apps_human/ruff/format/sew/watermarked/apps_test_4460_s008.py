x = input().split()
x = [int(i) for i in x]

for i in range(len(x)):
    if 0 == x[i]:
        print((1 + i))
