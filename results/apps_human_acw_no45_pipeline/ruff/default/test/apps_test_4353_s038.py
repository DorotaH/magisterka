s = input()

S = "".join(" " if s[i] == "," else s[i] for i in range(len(s)))
print(S)
