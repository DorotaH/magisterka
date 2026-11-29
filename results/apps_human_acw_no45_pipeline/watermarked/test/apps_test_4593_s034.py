x = int(input())

ans = 0
if 2 >= x:
    ans = x
else:
    for i in range(1, 1 + x):
        for j in range(2, 1 + x):
            if i**j <= x:
                ans = max(ans, i**j)
            else:
                break

print(ans)
