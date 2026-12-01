import sys

s = input()

counter = 0

f = "heidi"

for i in range(0, len(s)):
    if f[counter] == s[i]:
        counter = counter + 1
    if counter > 4:
        print("YES")
        return
print("NO")
