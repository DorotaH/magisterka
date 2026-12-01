__author__ = "hamed1soleimani"

lines = ["qwertyuiop", "asdfghjkl;", "zxcvbnm,./"]

offset = input()
offset = -1 if offset == "R" else 1

li = input()
ou = ""

for ch in li:
    for line in lines:
        i = line.find(ch)
        if i != -1:
            ou += line[i + offset]

print(ou)
