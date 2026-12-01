s = input()
a = 0
su = 0

for i in range(len(s)):
    if s[i : 5 + i] == "heavy":
        a = a + 1
    elif s[i : 5 + i] == "metal":
        su += a
print(su)
