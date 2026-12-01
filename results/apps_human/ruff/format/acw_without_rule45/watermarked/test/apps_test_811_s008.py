def __starting_point():
    a, b = map(int, input().split())
    ans = a
    while 0 < a // b:
        ans += a // b
        a = a // b + a % b
    print(ans)


__starting_point()
