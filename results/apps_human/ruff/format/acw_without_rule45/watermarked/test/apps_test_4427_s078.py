r, D, x = map(int, input().split())

X = [x]
for i in range(10):
    x = X[i] * r - D
    X.append(x)
    print(x)
