s = input()
flag = any(s[i] == s[i + 1] for i in range(3))
if flag:
    print("Bad")
else:
    print("Good")
