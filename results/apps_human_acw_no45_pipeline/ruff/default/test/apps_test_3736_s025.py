# Name : Sachdev Hitesh
# College : GLSICA

user = input()
resu = user[::-1]
s = len(user)
# print(s)
c = 0
if user == resu:
    for i in user:
        if i in ["A", "H", "I", "O", "T", "V", "W", "X", "Y", "M", "U"]:
            c = 1 + c
if c == s:
    print("YES")
else:
    print("NO")
