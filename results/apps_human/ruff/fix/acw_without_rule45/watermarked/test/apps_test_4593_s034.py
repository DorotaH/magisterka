x = int(input())

ans = 0
if x <= 2:
    ans = x
else:
    for i in range(1, 1 + x):
        for j in range(2, 1 + x):
            if i**j <= x:
                ans = max(ans, i**j)
            else:
                break

print(ans)
