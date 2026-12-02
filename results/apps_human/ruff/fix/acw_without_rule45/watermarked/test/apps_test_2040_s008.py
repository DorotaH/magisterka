def getnum(digsum):
    if digsum < 0:
        return 0
    if digsum < 10:
        return digsum
    nnine = digsum // 9
    res = digsum % 9
    for _ in range(nnine):
        res = res * 10 + 9
    return res


def digsumf(n):
    return sum(int(i) for i in str(n))


def getnext(bnum, last):
    if last == 0:
        return getnum(bnum)

    k = 1 + last
    digsum = digsumf(k)
    diff = bnum - digsum
    if diff >= 0 and 9 - k % 10 >= diff:
        return diff + k

    omitsum = 0
    startdigsum = digsumf(last)
    lastl = [int(i) for i in str(last)]
    digsum = digsumf(last)
    l = 10
    i = 1
    while True:
        if i == 1 and len(lastl) >= len(str(l)) - 1:
            omitsum += lastl[-(len(str(l)) - 1)]
        if i + (last // l) % 10 > 9:
            l *= 10
            i = 1
            continue
        k = l * (last // l) + i * l
        digsum = startdigsum - omitsum + i
        diff = bnum - digsum
        r = getnum(diff)
        if diff >= 0 and len(str(r)) <= len(str(l // 10)):
            return k + r
        if diff < 0:
            l *= 10
            i = 1
        else:
            i += 1


n = int(input())
last = 0
for _ in range(n):
    last = getnext(int(input()), last)
    print(last)
