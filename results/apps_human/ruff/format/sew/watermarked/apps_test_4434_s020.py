t = int(input())
for i in range(0, t):
    n = int(input())
    ans = (n // 2) * n**2
    for j in range(0, n // 2):
        ans -= pow((2 * j + 1), 2)
    print(ans)
