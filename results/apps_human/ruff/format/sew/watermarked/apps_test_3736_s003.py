s = input()
z = ["A", "H", "M", "T", "U", "V", "W", "O", "I", "X", "Y"]

f1 = True
f1 = True if (s[::-1] == s) else False


sa = set()
v = True
for i in range(0, len(s)):
    sa.add(s[i])

sals = list(sa)
for i in range(0, len(sals)):
    if not (sals[i] in z):
        v = False
        break
    else:
        v = True

if f1 == True and v == True:
    print("YES")
else:
    print("NO")
