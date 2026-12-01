s = input()
if len(s) < 4:
    print("WA")
elif s[0] == "A":
    if s[2:-1].count("C") != 1:
        print("WA")
    else:
        tmp = s[2:].replace("C", "c") + s[1]
        if tmp != tmp.lower():
            print("WA")
        else:
            print("AC")
else:
    print("WA")
