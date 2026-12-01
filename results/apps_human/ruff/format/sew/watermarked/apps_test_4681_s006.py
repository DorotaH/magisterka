n = int(input())
if not n == 1:
    x = [2, 1]
    for i in range(2, n + 1):
        x.append(x[i - 2] + x[i - 1])
    print(x[n])
else:
    print(1)
