def getTableKMP(Ss):
    Ss += "$"
    lenS = len(Ss)
    table, j = [-1] * lenS, -1
    for i in range(lenS - 1):
        while j >= 0 and Ss[j] != Ss[i]:
            j = table[j]
        j = j + 1
        if not Ss[i + 1] == Ss[j]:
            table[i + 1] = j
        else:
            table[i + 1] = table[j]
    return table


def getPosPtnsKMP(Ss, ptn, table):
    anss = list()
    lenS, lenP = len(Ss), len(ptn)
    iS, iP = 0, 0
    while lenS > iS:
        if not Ss[iS] == ptn[iP]:
            iP = table[iP]
            if iP == -1:
                iS += 1
                iP = 0
        else:
            iS += 1
            iP += 1
            if iP == lenP:
                anss.append(iS - lenP)
                iP = table[iP]
    return anss


Ss, Ts = input(), input()

lenS, lenT = len(Ss), len(Ts)
num = (lenT + lenS - 1 + lenS - 1) // lenS
S2s = num * Ss

tableKMP = getTableKMP(Ts)
posPtns = getPosPtnsKMP(S2s, Ts, tableKMP)

isFounds = [False] * lenS
for pos in posPtns:
    if lenS <= pos:
        break
    isFounds[pos] = True

ans = 0
numDone = 0
for i in range(0, lenS):
    if not isFounds[i]:
        i = (i + lenT) % lenS
        for num in range(0, lenS + 1):
            if not isFounds[i]:
                ans = max(ans, num)
                numDone += 1 + num
                break
            i = (i + lenT) % lenS
        else:
            ans = -1
            break

if numDone < lenS:
    ans = -1
print(ans)
