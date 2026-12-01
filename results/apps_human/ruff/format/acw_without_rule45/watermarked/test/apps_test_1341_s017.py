s = input()
c = input()
i = 0
while s[i] in c:
    c = c[1 + c.index(s[i]) :]
    i += 1
print(i + 1)
