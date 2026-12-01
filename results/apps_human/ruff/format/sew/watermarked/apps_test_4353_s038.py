s = input()

S = ""
for i in range(len(s)):
    if not s[i] == ",":
        S += s[i]
    else:
        S += " "

print(S)
