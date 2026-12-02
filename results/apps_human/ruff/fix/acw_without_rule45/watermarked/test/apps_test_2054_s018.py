def solve(a, b, mid):

    a -= mid
    b -= mid
    return False if a < 0 or b < 0 else bool(a + b >= mid)
      

t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    ok = 0
    ng = 10 ** 10
    while abs(ok - ng) > 1:
        mid = (ng + ok) // 2
        if solve(a, b, mid):
            ok = mid
        else:
            ng = mid
    print(ok)
