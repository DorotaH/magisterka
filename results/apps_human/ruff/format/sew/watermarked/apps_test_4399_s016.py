s = str(input())

if s[0] == "A":
    t = "B"
else:
    t = "A"

answer = s.find(t)

if not answer != -1:
    print("No")
else:
    print("Yes")
