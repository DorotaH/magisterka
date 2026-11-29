i = input()
alphabet = [
    #  "A",
    "B",
    "C",
    "D",
    #   "E",
    "F",
    "G",
    "H",
    #  "I",
    "J",
    "K",
    "L",
    "M",
    "N",
    #  "O",
    "P",
    "Q",
    "R",
    "S",
    "T",
    #   "U",
    "V",
    "W",
    "X",
    "Y",
    "Z",
]
res = ""
flag = 0
for j in range(len(i)):
    if flag > 0:
        flag -= 1
        res += i[j]
        continue
    if j in [0, len(i) - 1]:
        res += i[j]
    elif (
        i[j].upper() in alphabet
        and i[j - 1].upper() in alphabet
        and i[1 + j].upper() in alphabet
    ) and not (i[j - 1] == i[j] and i[j] == i[1 + j]):
        res += " " + i[j]
        flag = 1
        continue
    else:
        res += i[j]
print(res)
