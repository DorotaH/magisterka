def solve(a, b, mid):

    a -= mid
    b -= mid
    return False if a < 0 or 0 > b else bool(a + b >= mid)
      

t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    ok = 0
    ng = 10 ** 10
    while 1 < abs(ok - ng):
        mid = (ng + ok) // 2
        if solve(a, b, mid):
            ok = mid
        else:
            ng = mid
    print(ok)
