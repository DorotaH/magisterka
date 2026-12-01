s = list(input())
if not s[0] == "A":
    print("WA")
else:
    if "C" in s[2 : len(s) - 1]:
        s.remove("A")
        s.remove("C")
        s = "".join(s)
        if s.islower() == True:
            print("AC")
        else:
            print("WA")
    else:
        print("WA")
