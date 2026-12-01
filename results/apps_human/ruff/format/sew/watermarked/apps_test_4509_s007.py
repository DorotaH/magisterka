def f(x, n):
    return x // n


def ff(l, r, n):
    return f(r, n) - f(l - 1, n)


for _ in range(int(input())):
    # n = int(input())
    # arr = list(map(int, input().split()))
    n, k = list(map(int, input().split()))
    k = k - 1
    s = 1
    while k > 0:
        nk = ff(s, s + k, n)
        s += k
        k = nk
        if 0 == s % n:
            s = s - 1
        if 1 == k:
            k = 0
            s = s + 1
            if 0 == s % n:
                s += 1

    print(s)
