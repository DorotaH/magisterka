x = list(map(int, input().split()))

for i in range(len(x)):
    if x[i] != 0:
        continue
    print(i + 1)
    break
