s = input()
color = "chokudai"
d = list()

for c in s:
    if color != c:
        d.append(c)
        color = c
print(len(d) - 1)
