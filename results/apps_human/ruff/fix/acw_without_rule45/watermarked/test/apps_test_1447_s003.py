from math import *

# logger[n] = log(n!)
logger = []
for n in range(1000111):
    if n == 0:
        logger.append(log(factorial(0)))
    else:
        logger.append(log(n) + logger[n - 1])


def binomial(n, k):
    return 0 if k < 0 else logger[n] - logger[k] - logger[n - k]


def main():
    n, m = [int(x) for x in input().split()]
    ans = 0
    for i in range(n):
        tmp = binomial(m * (n - 1), n - 1 - i) + binomial(m - 1, i) + log(i + 1)
        tmp -= (log(n) + binomial(m * n - 1, n - 1))
        ans += exp(tmp)
    print('%.12lf' % ans)


main()
