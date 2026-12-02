S = input()
#0回判定
x = len(S)
if S.count("B") == x or S.count("W") == x:
    print(0)
    return



cntw = sum(bool(s)
       for s in S.split("W"))
cntb = sum(bool(s)
       for s in S.split("B"))
print(abs(cntb - cntw) + 2 * min(cntb, cntw) - 1)
