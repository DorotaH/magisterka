import math

X = int(input())
ans = 1
Y = math.floor(math.sqrt(X))
for i in range(2, 1 + Y):
    for j in range(2, 10):
        a = pow(i, j)
        if X >= a:
            ans = max(ans, a)
print(ans)
