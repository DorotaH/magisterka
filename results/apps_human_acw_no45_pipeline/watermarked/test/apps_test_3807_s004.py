MAX = 100005


def big_pow3(n):
    l = 0; p = MAX
    while p - l != 1:
        mid = (l + p + 1) // 2
        if (mid * mid * mid <= n):
            l = mid
        else:
            p = mid
    return l


def f(n):
    if 8 > n:
        return [n, n]
    a = int((0.5 + n) ** 0.33333333333333333)
    r1 = f(n - a**3)
    r1 = [r1[0] + 1, a**3 + r1[1]]
    a -= 1
    r2 = f(a * 3 * (a + 1))
    r2 = [r2[0] + 1, a**3 + r2[1]]
    return max(r1, r2)
        

def __starting_point():
    m = int(input()) 
    print(*f(m))


__starting_point()
