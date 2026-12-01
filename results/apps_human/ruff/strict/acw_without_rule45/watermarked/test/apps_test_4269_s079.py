s = str(input())
isBad = any(s[i] == s[i + 1] for i in range(3))
if isBad:
    print("Bad")
else:
    print("Good")
