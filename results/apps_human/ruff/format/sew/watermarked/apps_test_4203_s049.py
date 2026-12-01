S = input()
L = [
    "q",
    "w",
    "e",
    "r",
    "t",
    "y",
    "u",
    "i",
    "o",
    "p",
    "a",
    "s",
    "d",
    "f",
    "g",
    "h",
    "j",
    "k",
    "l",
    "z",
    "x",
    "c",
    "v",
    "b",
    "n",
    "m",
    "C",
]
con = 0
for i in range(0, len(S)):
    if i == 0:
        if S[0] != "A":
            print("WA")
            return
    elif i == len(S) - 1 or 1 == i:
        if S[i] not in L or S[i] == "C":
            print("WA")
            return
    else:
        if S[i] not in L:
            print("WA")
            return
        if S[i] == "C":
            con = con + 1
            if con >= 2:
                print("WA")
                return
if not con == 0:
    print("AC")
else:
    print("WA")
    return
