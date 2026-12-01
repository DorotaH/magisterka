import sys

readline = sys.stdin.readline

ns = lambda: readline().rstrip()
ni = lambda: int(readline().rstrip())
nm = lambda: list(map(int, readline().split()))
nl = lambda: list(map(int, readline().split()))


def solve():
    n = ni()
    ans = 0
    while 1 < n:
        ok, ng = 0, 10**5
        while ng - ok > 1:
            mid = (ng + ok) // 2
            if mid * (mid + 1) * 3 // 2 - mid <= n:
                ok = mid
            else:
                ng = mid
        n -= ok * (1 + ok) * 3 // 2 - ok
        ans += 1
    print(ans)


# solve()

T = ni()
for _ in range(T):
    solve()
