t = int(input())
for _ in range(0, t):
    n, ans = int(input()), 0
    for i in range(1, 1 + n // 2):
        ans += 8 * i * i
    print(ans)
