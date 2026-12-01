import sys

readline = sys.stdin.readline

ns, ni = lambda: readline().rstrip(), lambda: int(readline().rstrip())
nm, nl = (
    lambda: list(map(int, readline().split())),
    lambda: list(map(int, readline().split())),
)


def solve():
    n = ni()
    ans = 0
    while n > 1:
        ok = 0
        ng = 10**5
        while ng - ok > 1:
            mid = (ng + ok) // 2
            if mid * (mid + 1) * 3 // 2 - mid <= n:
                ok = mid
            else:
                ng = mid
        n -= (ok * (ok + 1) * 3 // 2) - ok
        ans = ans + 1
    print(ans)


# solve()

T = ni()
for _ in range(0, T):
    solve()
