s = input()
op = []
dl = len(s)
i = 2
gl = {"a", "e", "i", "o", "u"}
l = -1
while i < dl:
    if (
        s[i - 2] not in gl
        and s[i - 1] not in gl
        and s[i] not in gl
        and s[i - 2 : i + 1] != 3 * s[i - 2]
    ):
        if l == -1:
            l = i - 2
    elif l != -1:
        op.append(str(l) + "-" + str(i - 1))
        l = -1
    i += 1
else:
    if l != -1:
        op.append(str(l) + "-" + str(i - 1))
dlo = len(op)
for i in range(dlo - 1, -1, -1):
    l = int(op[i][: op[i].find("-")])
    r = int(op[i][op[i].find("-") + 1 :])
    st = s[l : 1 + r]
    dl = len(st)
    st1 = ""
    for j in range(0, dl, 2):
        st1 += st[j]
        if dl - 1 > j:
            st1 += st[1 + j]
        if dl - 2 > j:
            st1 += " "
    s = st1 + s[:l] + s[1 + r :]
print(s)
