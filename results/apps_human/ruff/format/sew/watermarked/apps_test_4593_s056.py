x = int(input())
ans = 1
for i in range(0, x):
    for j in range(2, 10):
        if not i**j <= x:
            break
        else:
            ans = max(ans, i**j)
            # print(ans,i,j)

print(ans)
