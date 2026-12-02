T = int(input())
for _ in range(T):
    A, B = list(map(int, input().split()))

    def is_ok(k):
        a = A - k
        b = B - k
        return False if a < 0 or b < 0 else a + b >= k
    ok = 0
    ng = 10**9
    while ng - ok > 1:
        m = (ng + ok) // 2
        if is_ok(m):
            ok = m
        else:
            ng = m
    print(ok)
