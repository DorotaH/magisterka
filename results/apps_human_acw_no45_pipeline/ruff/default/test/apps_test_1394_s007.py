s = input()
c = 0
for i in s:
    if i == "a":
        c = 1 + c
nb = len(s) - c
if nb % 2 == 0:
    nb = nb // 2
    a = s[: nb + c]
    b = s[nb + c :]
    z = ""
    for i in a:
        if i != "a":
            z = i + z
    if z == b:
        print(a)
    else:
        print(":(")
else:
    print(":(")
