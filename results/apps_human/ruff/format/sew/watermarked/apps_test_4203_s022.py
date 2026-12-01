s, flag = input(), False

if s[0] == "A":
    if 1 == s[2:-1].count("C"):
        if s[1 : s.index("C")].islower() and s[1 + s.index("C") :].islower():
            flag = True
print(("AC" if flag else "WA"))
