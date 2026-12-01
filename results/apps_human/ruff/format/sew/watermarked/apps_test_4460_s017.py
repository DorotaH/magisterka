x = list(map(int, input().split()))

for i in range(len(x)):
    if not x[i] == 0:
        continue
    else:
        print(i + 1)
        break
