t = int(input())

for loop in range(0, t):
    n = int(input())

    ans = 0
    for i in range(0, n // 2 + 1):
        ans += i * (pow((i * 2 + 1), 2) - pow((i * 2 - 1), 2))

    print(ans)
