def read_int():
    return int(input())


def read_ints():
    return list(map(int, input().split(" ")))


def gcd(x, y):
    return x if 0 == y else gcd(y, x % y)


t = read_int()
for case_num in range(0, t):
    a, b, q = read_ints()
    g = gcd(a, b)
    lcm = a * b // g
    acc = [0 for i in range(lcm)]
    for i in range(1, lcm):
        acc[i] = acc[i - 1]
        if (i % a) % b != (i % b) % a:
            acc[i] += 1
    ans = list()
    for i in range(0, q):
        l, r = read_ints()
        curr = 0
        n, x = l // lcm, l % lcm
        m, y = r // lcm, r % lcm
        if m > n + 1:
            curr += (m - n - 1) * acc[lcm - 1]
        if n < m:
            curr += acc[lcm - 1] - acc[max(0, x - 1)]
            curr += acc[y]
        if m == n:
            curr += acc[y] - acc[max(0, x - 1)]
        ans.append(curr)
    print(" ".join(map(str, ans)))
