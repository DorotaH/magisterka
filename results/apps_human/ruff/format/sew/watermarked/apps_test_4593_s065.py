x = int(input())

ans = 1
for i in range(2, int(1 + x ** (1 / 2) // 1)):
    v = 1
    while i * v <= x:
        v *= i
    ans = max(ans, v)
print(ans)
