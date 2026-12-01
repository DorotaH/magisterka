a, b = [int(x) for x in input().split()]
for i in range(1, 4):
    if i not in [a, b]:
        print(i)
