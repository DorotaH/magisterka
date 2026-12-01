x = int(input())
ans = 0
for i in range(0, x + 1):
    for j in range(2, 10):
        if i**j <= x:
            ans = max(ans, i**j)
print(ans)
