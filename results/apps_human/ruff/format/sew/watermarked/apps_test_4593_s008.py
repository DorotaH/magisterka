x = int(input())
ans = 1
for i in range(2, 1 + int(x**0.5)):
    k = 1
    temp = 1
    while x >= temp:
        ans = max(ans, temp)
        temp = i**k
        k = k + 1
print(ans)
