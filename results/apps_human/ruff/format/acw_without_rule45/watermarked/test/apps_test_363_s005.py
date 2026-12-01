n = int(input())


def countd(n):
    d = 0
    while 10**d <= n:
        d += 1
    count = 0
    while 0 < d:
        tens = 10 ** (d - 1)
        count += (n - tens + 1) * d
        n = tens - 1
        d -= 1
    return count


print(countd(n))
