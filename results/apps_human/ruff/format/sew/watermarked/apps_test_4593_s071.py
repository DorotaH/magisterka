X = int(input())
ans = 0
for i in range(0, X + 1):
    if not i * i <= X:
        break
    else:
        sum = i * i
        for j in range(X):
            if i**j > X:
                break
            sum = max(sum, i**j)
    ans = max(ans, sum)

print(ans)
