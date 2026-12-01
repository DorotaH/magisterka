s = input()
flag = False
for i in range(3):
    if s[i] == s[i + 1]:
        flag = True
if not flag:
    print("Good")
else:
    print("Bad")
