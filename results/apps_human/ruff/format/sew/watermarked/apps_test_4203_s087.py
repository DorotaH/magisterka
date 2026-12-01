S = list(input())

if not (S[0] == "A" and S[2:-1].count("C") == 1):
    print("WA")
else:
    S.pop(S[2:-1].index("C") + 2)
    S.pop(0)
    if "".join(S) == "".join(S).lower():
        print("AC")
    else:
        print("WA")
