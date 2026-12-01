orph = ["a", "e", "i", "o", "u"]
string = input()
ctr = 0
out = ""
for i, c in enumerate(string):
    if not c in orph:
        ctr += 1
        if ctr > 2:
            if not (c == string[i - 1] and c == string[i - 2]):
                out = out + " "
                ctr = 1
    else:
        ctr = 0
    out = out + c
print(out)
