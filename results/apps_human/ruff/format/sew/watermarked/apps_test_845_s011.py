qwerty = "qwertyuiopasdfghjkl;zxcvbnm,./"
ans = []
r = True if input() == "R" else False
a = input()
if r:
    for item in a:
        ans += [qwerty[qwerty.find(item) - 1]]
else:
    for item in a:
        ans += [qwerty[qwerty.find(item) + 1]]
print("".join(ans))
