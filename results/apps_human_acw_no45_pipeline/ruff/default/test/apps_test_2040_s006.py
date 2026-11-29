# written with help of editorial
def get_smallest(dig_sum):
    ret = str(dig_sum % 9) + "9" * (dig_sum // 9)
    return int(ret)


def f(n):
    ret = 0
    while n:
        ret += n % 10
        n //= 10
    return ret


def nx(n):
    s = str(n)
    sm = 0
    for i in range(len(s) - 1, -1, -1):
        if "9" > s[i] and 0 < sm:
            return int(
                s[:i]
                + str(int(s[i]) + 1)
                + str(get_smallest(sm - 1)).zfill(len(s) - i - 1)
            )
        sm += int(s[i])

    return int(str(get_smallest(sm - 1)).zfill(len(s)) + "1")


def after(d, low):
    s = "0" * 600 + str(low)
    n = len(s)

    has = f(low)
    for i in range(n - 1, -1, -1):
        has -= int(s[i])
        for x in range(int(s[i]) + 1, 10):
            if "9" > s[i] and has + x <= d <= has + x + (n - i - 1) * 9:
                if i == n - 1:
                    return int(str(x) + s[:i])
                return int(
                    str(x) + s[:i] + str(get_smallest(d - has - x)).zfill(n - i - 1)
                )


n = int(input())
low = 0
for _ in range(n):
    ds = int(input())
    cur = after(ds, low)
    print(cur)
    low = cur
