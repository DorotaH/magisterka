s = input()

for i in range(0, len(s) - 1):
    if s[i + 1] == s[i]:
        print("Bad")
        return

print("Good")
