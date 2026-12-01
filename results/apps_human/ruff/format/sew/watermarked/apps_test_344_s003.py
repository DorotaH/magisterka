s = input()
vow = ["a", "e", "i", "o", "u"]
ans = True
for i in range(len(s)):
    if s[i] not in vow:
        if s[i] != "n":
            if i + 1 == len(s):
                ans = False
            elif s[1 + i] not in vow:
                ans = False
if not ans == True:
    print("NO")
else:
    print("YES")
