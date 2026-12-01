S = str(input())

if S[3] == "7":
    S = "8" + S[:3] + S[4:]
print(S)
