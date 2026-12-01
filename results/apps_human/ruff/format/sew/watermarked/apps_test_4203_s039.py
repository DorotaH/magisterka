s = input()

if (s[0] == "A") and (1 == s[2:-1].count("C")):
    for i in range(1, len(s)):
        if s[i] != "C":
            if not s[i] in "abcdefghijklmnopqrstuvwxyz":
                print("WA")
                return
    print("AC")
    return

print("WA")
