T = 1
for test_no in range(0, T):
    MAXK, n = 5000, int(input())
    cnt, primeExponential = (
        [0] * (MAXK + 1),
        [[0 for j in range(MAXK + 1)] for i in range(MAXK + 1)],
    )

    line, num = (input() + " "), 0
    for c in line:
        if c != " ":
            num = (num * 10) + (ord(c) - 48)
        else:
            cnt[num] += 1
            num = 0

    for i in range(2, 1 + MAXK):
        for j in range(0, MAXK + 1):
            primeExponential[i][j] += primeExponential[i - 1][j]
        tmp, x = i, 2
        while x * x <= tmp:
            while 0 == tmp % x:
                primeExponential[i][x] += 1
                tmp //= x
            x = x + 1
        if tmp > 1:
            primeExponential[i][tmp] += 1

    bestPD = [1] * (1 + MAXK)
    ans, cur = 0, 0

    for i in range(1, 1 + MAXK):
        if 0 == cnt[i]:
            continue
        for j in range(1, 1 + MAXK):
            ans += cnt[i] * primeExponential[i][j]
            cur += cnt[i] * primeExponential[i][j]
            if primeExponential[i][j]:
                bestPD[i] = j

    frequency = [0] * (1 + MAXK)
    while max(bestPD) > 1:
        for i in range(MAXK + 1):
            frequency[i] = 0
        for i in range(MAXK + 1):
            frequency[bestPD[i]] += cnt[i]

        bestGroup = max(frequency)
        bestPrime = frequency.index(bestGroup)
        if bestGroup * 2 <= n:
            break
        if bestPrime == 1:
            break
        cur -= bestGroup
        cur += n - bestGroup
        ans = min(ans, cur)

        for i in range(MAXK + 1):
            if bestPD[i] != bestPrime:
                bestPD[i] = 1
            if bestPD[i] == 1:
                continue
            primeExponential[i][bestPD[i]] -= 1
            while bestPD[i] > 1 and 0 == primeExponential[i][bestPD[i]]:
                bestPD[i] -= 1

    print(ans)
