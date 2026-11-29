a = int(input())
ans = 0
i = 1
while a >= i**2:
    for j in range(1, 1000):
        if i**j <= a and i**j > ans:
            ans = i**j
        if i**j > a:
            break
    i += 1
print(ans)
