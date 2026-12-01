n = int(input())

for i in range(0, n):
    ans = 0
    x, y = list(map(int, input().split()))
    if x < y:
        x, y = y, x

    while y > 0:
        ans += x // y
        x = x % y
        x, y = y, x
    print(ans)
