x = int(input())
ans = 1
for i in range(1, 1 + x):
    for j in range(2, 11):
        if not i**j <= x:
            break
        else:
            ans = max(ans, i**j)
print(ans)
