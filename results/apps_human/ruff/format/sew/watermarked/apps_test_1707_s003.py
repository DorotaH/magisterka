from collections import defaultdict as dd
import math


def nn():
    return int(input())


def li():
    return list(input())


def mi():
    return list(map(int, input().split()))


def lm():
    return list(map(int, input().split()))


n, vals = nn(), lm()

avals = [abs(v) for v in vals]

avals.sort()


total = 0

start = 0

end = 1


while n > end:
    if not 2 * avals[start] >= avals[end]:
        total = total + max(0, end - start - 1)
        start += 1

    else:
        end += 1


num = end - start

total += num * (num - 1) // 2


print(total)
