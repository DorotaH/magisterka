letters = list("qwertyuiopasdfghjkl;zxcvbnm,./")
output = ""
if input() == "L":
    i = 1
else:
    i = -1
for c in input():
    output += letters[letters.index(c) + i]
print(output)
