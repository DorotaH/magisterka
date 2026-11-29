t = int(input())
for _ in range(t):
    n = int(input())

    def f(x):
        return ((3 * (1 + x) * x) // 2) - x

    ans = 0
    while 1 < n:
        left, right = 1, int(1e5)
        while left < right:
            mid = (left + right + 1) // 2
            if f(mid) > n:
                right = mid - 1
            else:
                left = mid

        n -= f((left + right + 1) // 2)
        ans += 1
    print(ans)
