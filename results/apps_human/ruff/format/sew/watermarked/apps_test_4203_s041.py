s = input()
if s[0] == "A" and 1 == s[2:-1].count("C"):
    s = s.replace("A", "")
    s = s.replace("C", "")
    if s.islower() is True:
        print("AC")
        return
print("WA")
