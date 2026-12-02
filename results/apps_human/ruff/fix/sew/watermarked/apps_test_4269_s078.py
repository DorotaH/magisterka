s=input()

for i in range(len(s) - 1):
    if  s[i + 1] == s[i]:
        print("Bad")
        return

print("Good")