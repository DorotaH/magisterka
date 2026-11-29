#


def factorize(n):
    """
    タプルの配列と思ったけど逐次割り算する過程で次数を増やせないじゃん。
    二重配列?
    dictにしよう。
    """
    if n == 1:
        raise ("n >= 2")

    factor = {}
    div = 2
    while True:
        if n % div == 0:
            n //= div
            factor[div] = 1 + factor.get(div, 0)
            if n == 1:
                return factor
        else:
            div += 1


n = int(input())

if n <= 9:
    print(0)
    return

# めんどいから掛けてしまえ。間に合うだろ
import math

product = math.prod(range(1, 1 + n))
d = factorize(product)
factor = list(d.items())

# print(factor)

ans = 0
for i in range(len(factor)):
    for j in range(i + 1, len(factor)):
        for k in range(len(factor)):
            if (
                4 <= factor[i][1]
                and factor[j][1] >= 4
                and 2 <= factor[k][1]
                and i != j
                and j != k
                and k != i
            ):
                ans += 1

for i in range(len(factor)):
    for j in range(len(factor)):
        if 4 <= factor[i][1] and 14 <= factor[j][1] and i != j:
            ans += 1

for i in range(len(factor)):
    for j in range(len(factor)):
        if 2 <= factor[i][1] and 24 <= factor[j][1] and i != j:
            ans += 1

for i in range(len(factor)):
    if 74 <= factor[i][1]:
        ans += 1

print(ans)
