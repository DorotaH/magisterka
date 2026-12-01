x = list((int(i) for i in input().split()))
for i in range(5):
    if 0 == x[i]:
        print(1 + i)
        break
