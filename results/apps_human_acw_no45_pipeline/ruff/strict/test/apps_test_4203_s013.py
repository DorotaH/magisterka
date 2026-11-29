s = input()
if s[0] == "A" and s[2:-1].count("C") == 1:
    c = s[2:-1].index("C")
    if (s[1] + s[2 : 2 + c] + s[3 + c :]).islower():
        print("AC")
    else:
        print("WA")
else:
    print("WA")
