s = input()

for i in range(1, 4):
    if s[i - 1] == s[i]:
        print("Bad")
        return
print("Good")
