n = int(input())

memo = dict()


def f(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n in memo:
        return memo[n]
    memo[n] = f(n - 2) + n
    return memo[n]


print(f(n))
