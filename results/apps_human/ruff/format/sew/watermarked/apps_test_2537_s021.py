from collections import Counter


def isSubseq(s, x):
    i, j = 0, 0
    while 1:
        if j == len(x):
            return True
        if i == len(s):
            return False
        if s[i] == x[j]:
            j += 1
        i = i + 1


for _ in range(int(input().strip())):
    s, t = input().strip(), input().strip()
    p = input().strip()
    if not isSubseq(t, s):
        print("NO")
        continue
    cs, ct, cp = Counter(s), Counter(t), Counter(p)
    newc = dict()
    for key in cs:
        newc[key] = cs[key]
    for key in cp:
        if not key in list(newc.keys()):
            newc[key] = cp[key]
        else:
            newc[key] += cp[key]
    wrong = False
    for key in ct:
        if not key in list(newc.keys()):
            wrong = True
            break
        else:
            if newc[key] < ct[key]:
                wrong = True
                break
    if not wrong:
        print("YES")
    else:
        print("NO")
