s = input()
f = 0
for i in range(len(s)):
    if s[i] == "h" and 0 == f:
        f = 1
    if s[i] == "e" and 1 == f:
        f = 2
    if s[i] == "i" and 2 == f:
        f = 3
    if s[i] == "d" and 3 == f:
        f = 4
    if s[i] == "i" and 4 == f:
        f = 5
        print("YES")
if f < 5:
    print("NO")
