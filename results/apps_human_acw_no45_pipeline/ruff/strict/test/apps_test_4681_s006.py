n = int(input())
if n == 1:
    print(1)
else:
    x = [2, 1]
    x.extend(x[i - 1] + x[i - 2] for i in range(2, 1 + n))
    print(x[n])
