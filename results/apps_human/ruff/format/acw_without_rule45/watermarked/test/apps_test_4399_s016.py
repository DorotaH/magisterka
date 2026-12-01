s = str(input())

t = "B" if s[0] == "A" else "A"
answer = s.find(t)

if answer != -1:
    print("Yes")
else:
    print("No")
