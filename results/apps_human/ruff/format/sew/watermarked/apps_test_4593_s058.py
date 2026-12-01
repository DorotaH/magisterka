X = int(input())
ans = 1
for i in range(2, 1 + X):
    for j in range(2, 1 + X):
        a = pow(i, j)
        if a > X:
            break
        elif a > ans:
            ans = a
print(ans)
