X = int(input())
ans = 0
for i in range(1 + X):
    if i * i > X:
        break
    sum = i * i
    for j in range(X):
        if i**j > X:
            break
        sum = max(sum, i**j)
    ans = max(ans, sum)

print(ans)
