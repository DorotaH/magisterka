S = list(input())
stl, countOfC = len(S) - 2, 0


if S[0] != "A":
    print("WA")
    return

for i in range(1, len(S)):
    if S[i].isupper():
        if not (i >= 2 and i <= stl and S[i] == "C"):
            print("WA")
            return
        else:
            countOfC += 1

if not countOfC == 1:
    print("WA")
else:
    print("AC")
