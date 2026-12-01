r, D, a = map(int, input().split())
x = [a]
for i in range(10):
    x.append(x[i] * r - D)
    print(x[i + 1])
