import math

X = int(input())
beki = []
beki.append(1)
Xruto = math.sqrt(X)
Xruto = math.floor(Xruto)
for i in range(2, 1 + Xruto):
    for j in range(0, 10):
        a = pow(i, j)
        if not a <= X:
            break
        else:
            beki.append(a)
print((max(beki)))
