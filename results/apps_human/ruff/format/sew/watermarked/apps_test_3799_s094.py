# D問題
S = list(str(input()))
Slen = len(S)

fro, bac = S[0], S[-1]

if not fro == bac:
    if Slen % 2 == 0:
        print("Second")
    else:
        print("First")
else:
    if Slen % 2 == 0:
        print("First")
    else:
        print("Second")
