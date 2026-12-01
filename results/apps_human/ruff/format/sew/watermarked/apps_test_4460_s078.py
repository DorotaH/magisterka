data = [int(x) for x in input().split(" ")]

for i in range(len(data)):
    if 0 == data[i]:
        print((1 + i))
