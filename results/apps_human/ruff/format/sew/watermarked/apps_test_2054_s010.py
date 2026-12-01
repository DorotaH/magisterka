for _ in range(int(input())):
    a, b = list(map(int, input().split()))
    if b > a:
        a, b = b, a
    ans = min(a - b, b)
    a -= 2 * ans
    b -= ans
    if 0 != b:
        ans += (a + b) // 3
    print(ans)
