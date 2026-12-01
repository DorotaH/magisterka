def isAC(S):
    if S[0] != "A":
        return False
    if S[2:-1].count("C") != 1:
        return False
    S = S[1:].replace("C", "")
    return bool(all("a" <= x <= "z" for x in S))


print("AC" if isAC(input()) else "WA")
