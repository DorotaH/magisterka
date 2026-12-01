n = int(input())
for i in range(0, n):
    a, b = map(int, input().split())
    if b < a:
        a, b = b, a
    ans = 0
    while a > 0:
        ans += b // a
        b %= a
        a, b = b, a
    print(ans)
