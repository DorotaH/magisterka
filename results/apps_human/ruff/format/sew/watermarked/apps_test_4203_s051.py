s, ans = input(), "WA"

if s[0] == "A":
    if 1 == s[2:-1].count("C"):
        index = 2 + s[2:-1].find("C")
        if s[1:index].islower() and s[1 + index :].islower():
            ans = "AC"
print(ans)
